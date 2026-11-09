# Models

Place an optional trained plant-disease classifier here as
`plant_disease_model.onnx`, then follow the instructions in the project
`README.md` (install `onnxruntime` and populate `MODEL_CLASS_NAMES` in
`agri/disease.py`).

Without a model the app uses a deterministic image heuristic and labels the
result as an estimate.
