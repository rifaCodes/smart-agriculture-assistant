"""Rice Leaf Disease Model Ingestion & Training Pipeline.

Dataset: https://www.kaggle.com/datasets/loki4514/rice-leaf-diseases-detection
Classes:
    - Brown Spot
    - Healthy (if present) / Leaf Scald
    - Hispa
    - Leaf Blast

This script supports:
1. Downloading the dataset using `mlcroissant` or Kagglehub.
2. Fine-tuning a lightweight MobileNetV3 / EfficientNet model with PyTorch.
3. Exporting the trained model directly to `models/plant_disease_model.onnx`
   for immediate, ultra-fast inference inside the Streamlit web application.

Usage:
    python scripts/train_rice_model.py --epochs 10 --batch-size 32
"""

import argparse
import os
import shutil
from pathlib import Path

# Paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent
MODELS_DIR = PROJECT_ROOT / "models"
OUTPUT_ONNX = MODELS_DIR / "plant_disease_model.onnx"
DATA_DIR = PROJECT_ROOT / "data" / "rice_leaf_diseases"

TARGET_CLASSES = [
    "Healthy Leaf",
    "Rice Brown Spot (Bipolaris oryzae)",
    "Rice Leaf Blast (Magnaporthe oryzae)",
    "Rice Hispa (Dicladispa armigera)",
    "Rice Leaf Scald (Microdochium oryzae)",
]


def fetch_dataset_with_croissant():
    """Fetch the Croissant JSON-LD and records metadata."""
    print("[1/4] Fetching metadata via mlcroissant...")
    try:
        import mlcroissant as mlc
        import pandas as pd

        croissant_url = (
            "https://www.kaggle.com/datasets/loki4514/rice-leaf-diseases-detection/croissant/download"
        )
        ds = mlc.Dataset(croissant_url)
        record_sets = ds.metadata.record_sets
        print(f"Record sets discovered: {record_sets}")
        df = pd.DataFrame(ds.records(record_set=record_sets[0].uuid))
        print(f"Loaded {len(df)} records from Croissant descriptor.")
        return df
    except Exception as e:
        print(f"[!] Croissant direct download note: {e}")
        print("    Falling back to standard Kaggle dataset download...")
        return None


def fetch_dataset_kaggle():
    """Download images directly via kagglehub or opendatasets if local folder not found."""
    if DATA_DIR.exists() and any(DATA_DIR.iterdir()):
        print(f"Found existing dataset at: {DATA_DIR}")
        return DATA_DIR

    print("[2/4] Downloading dataset images from Kaggle...")
    try:
        import kagglehub

        download_path = kagglehub.dataset_download("loki4514/rice-leaf-diseases-detection")
        print(f"Dataset downloaded to cache: {download_path}")

        DATA_DIR.mkdir(parents=True, exist_ok=True)
        # Move or link files to data directory
        for item in Path(download_path).iterdir():
            dest = DATA_DIR / item.name
            if item.is_dir() and not dest.exists():
                shutil.copytree(item, dest)
            elif item.is_file() and not dest.exists():
                shutil.copy2(item, dest)

        return DATA_DIR
    except Exception as e:
        print(f"Failed to auto-download via kagglehub: {e}")
        print(f"Please manually extract the dataset images into: {DATA_DIR}")
        return None


def train_and_export(data_path: Path, epochs: int = 5, batch_size: int = 32):
    """Fine-tune MobileNetV3 and export to ONNX."""
    import torch
    import torch.nn as nn
    from torch.utils.data import DataLoader
    from torchvision import datasets, models, transforms

    print(f"[3/4] Preparing data and training MobileNetV3 (Epochs: {epochs})...")
    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using computing device: {device}")

    # Standard 224x224 leaf transformations (matches models/registry.json ImageNet spec)
    transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.RandomHorizontalFlip(),
        transforms.RandomRotation(15),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225]),
    ])

    dataset = datasets.ImageFolder(root=str(data_path), transform=transform)
    num_classes = len(dataset.classes)
    print(f"Detected classes ({num_classes}): {dataset.classes}")

    train_loader = DataLoader(dataset, batch_size=batch_size, shuffle=True)

    # Use lightweight MobileNetV3 Small (fast CPU inference in Streamlit)
    model = models.mobilenet_v3_small(weights=models.MobileNet_V3_Small_Weights.DEFAULT)
    model.classifier[3] = nn.Linear(model.classifier[3].in_features, num_classes)
    model = model.to(device)

    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)

    model.train()
    for epoch in range(epochs):
        running_loss = 0.0
        for inputs, labels in train_loader:
            inputs, labels = inputs.to(device), labels.to(device)
            optimizer.zero_grad()
            outputs = model(inputs)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()
            running_loss += loss.item() * inputs.size(0)

        epoch_loss = running_loss / len(dataset)
        print(f"Epoch [{epoch+1}/{epochs}] Loss: {epoch_loss:.4f}")

    print("[4/4] Exporting model to ONNX format...")
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    model.eval()
    dummy_input = torch.randn(1, 3, 224, 224, device=device)

    torch.onnx.export(
        model,
        dummy_input,
        str(OUTPUT_ONNX),
        export_params=True,
        opset_version=14,
        do_constant_folding=True,
        input_names=["input"],
        output_names=["output"],
        dynamic_axes={"input": {0: "batch_size"}, "output": {0: "batch_size"}},
    )

    print(f"Successfully exported ONNX model to: {OUTPUT_ONNX}")


def main():
    parser = argparse.ArgumentParser(description="Train Rice Leaf Disease Classifier")
    parser.add_argument("--epochs", type=int, default=5, help="Number of training epochs")
    parser.add_argument("--batch-size", type=int, default=32, help="Batch size")
    args = parser.parse_args()

    fetch_dataset_with_croissant()
    data_path = fetch_dataset_kaggle()

    if data_path and any(data_path.iterdir()):
        try:
            train_and_export(data_path, epochs=args.epochs, batch_size=args.batch_size)
        except ImportError as e:
            print(f"[!] PyTorch/Torchvision required for training: {e}")
            print("    Run: pip install torch torchvision")
    else:
        print("[!] Dataset path empty. Run this script in Google Colab or Kaggle Notebook.")


if __name__ == "__main__":
    main()
