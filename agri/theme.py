"""Design system: global CSS + reusable HTML components for Concept 1 (Modern Bio-Agri)."""

from __future__ import annotations

import html
import math
from typing import Optional

from .icons import icon
from .i18n import t, to_bangla_digits
from .illustrations import illustration
from .media import picture


THEME_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&family=JetBrains+Mono:wght@400;500&display=swap');

:root{
  --ag-bg:#f3f7f2;
  --ag-bg-subtle:#e9f3e7;
  --ag-surface:#ffffff;
  --ag-surface-2:#eaf3e8;
  --ag-text:#0d2818;
  --ag-muted:#4f6d5b;
  --ag-border:#dae7d8;
  --ag-border-hover:#b8d6b5;
  --ag-primary:#15803d;
  --ag-primary-2:#16a34a;
  --ag-primary-soft:#dcfce7;
  --ag-primary-glow:rgba(22,163,74,0.22);
  --ag-accent:#f59e0b;
  --ag-accent-glow:rgba(245,158,11,0.20);
  --ag-danger:#dc2626;
  --ag-radius:16px;
  --ag-radius-sm:10px;
  --ag-radius-lg:22px;
  --ag-shadow-sm:0 2px 8px rgba(13,40,24,.05);
  --ag-shadow-md:0 12px 32px rgba(13,40,24,.08);
  --ag-shadow-lg:0 24px 60px rgba(13,40,24,.12);
}

html, body, .stApp, [data-testid="stAppViewContainer"]{
  font-family:'Hind Siliguri', 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  color:var(--ag-text);
}
.stApp{
  background:
    radial-gradient(1100px 520px at 105% -5%, rgba(22,163,74,.10), transparent 60%),
    radial-gradient(900px 480px at -10% 8%, rgba(245,158,11,.08), transparent 55%),
    var(--ag-bg);
}
[data-testid="stHeader"]{background:transparent;}
[data-testid="stToolbar"]{right:1rem;}
#MainMenu, footer{visibility:hidden;}
[data-testid="stAppDeployButton"]{display:none !important;}
.block-container{
  padding-top:1.2rem;
  padding-bottom:3.5rem;
  max-width:1220px;
  animation:agFadeUp .35s ease both;
}
[data-testid="stVerticalBlock"]{gap:.9rem;}
[data-testid="stHorizontalBlock"]{gap:1rem;}
[data-testid="stCaptionContainer"]{color:var(--ag-muted) !important;}
[data-testid="stAppViewContainer"] [data-testid="stWidgetLabel"] p,
[data-testid="stAppViewContainer"] [data-testid="stCheckbox"] label p{
  color:var(--ag-text) !important;font-weight:600 !important;
}

/* ---------- animations ---------- */
@keyframes agFadeUp{from{opacity:0;transform:translateY(8px);}to{opacity:1;transform:none;}}
@keyframes agFloat{0%,100%{transform:translateY(0);}50%{transform:translateY(-6px);}}
@keyframes agPulse{0%,100%{opacity:.6;transform:scale(.96);}50%{opacity:1;transform:scale(1.04);}}
@keyframes agSpin{to{transform:rotate(360deg);}}

@keyframes aiOrbFloat{
  0%,100%{transform:scale(1) translateY(0);filter:hue-rotate(0deg);}
  50%{transform:scale(1.06) translateY(-5px);filter:hue-rotate(25deg);}
}
@keyframes aiRingSpin{
  from{transform:rotate(0deg);}
  to{transform:rotate(360deg);}
}
@keyframes aiRingSpinRev{
  from{transform:rotate(360deg);}
  to{transform:rotate(0deg);}
}
@keyframes aiOrbListen{
  0%{transform:scale(1.02);}
  100%{transform:scale(1.20);}
}
@keyframes aiOrbProcess{
  0%{transform:rotate(0deg) scale(1.04);}
  50%{transform:rotate(180deg) scale(0.96);}
  100%{transform:rotate(360deg) scale(1.04);}
}
@keyframes aiOrbSpeak{
  0%{transform:scale(0.97) rotate(-4deg);}
  100%{transform:scale(1.15) rotate(4deg);}
}
@keyframes aiOrbShake{
  0%,100%{transform:translateX(0);}
  25%{transform:translateX(-6px);}
  75%{transform:translateX(6px);}
}
@keyframes laserSweep{
  0%,100%{top:8%;}
  50%{top:90%;}
}

/* ---------- accessibility ---------- */
a:focus-visible, button:focus-visible, input:focus-visible, textarea:focus-visible, [tabindex]:focus-visible{
  outline:3px solid rgba(22,163,74,.45) !important;
  outline-offset:2px !important;
}

/* ---------- sidebar ---------- */
[data-testid="stSidebar"]{
  background:linear-gradient(180deg,#072e1b 0%,#0c3b24 45%,#114b2e 100%);
  border-right:1px solid rgba(255,255,255,.08);
}
[data-testid="stSidebar"] [data-testid="stSidebarContent"]{padding-top:.6rem;}
[data-testid="stSidebar"] .block-container{padding-top:1rem;max-width:100%;}
[data-testid="stSidebar"] *{color:#e9f6ee;}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p{color:#b9dcc7;}

.ag-brand{display:flex;align-items:center;gap:.75rem;padding:.3rem .25rem 1.2rem;}
.ag-logo{
  width:46px;height:46px;border-radius:14px;display:grid;place-items:center;flex:0 0 auto;
  color:#ffffff;background:linear-gradient(135deg,#16a34a,#15803d);
  box-shadow:0 8px 22px rgba(22,163,74,.4);
}
.ag-brand-name{font-weight:800;font-size:1.15rem;letter-spacing:-.01em;color:#fff;line-height:1.2;}
.ag-brand-sub{font-size:.78rem;color:#a7d7b9;letter-spacing:.02em;}

[data-testid="stSidebar"] .stButton > button,
[data-testid="stSidebar"] [data-testid="stBaseButton-secondary"],
[data-testid="stSidebar"] [data-testid="stBaseButton-primary"]{
  width:100% !important;
  display:flex !important;
  align-items:center !important;
  justify-content:flex-start !important;
  gap:.75rem !important;
  padding:.65rem .95rem !important;
  border-radius:12px !important;
  font-weight:600 !important;
  font-size:.95rem !important;
  letter-spacing:.01em !important;
  transition:all .18s ease !important;
  text-align:left !important;
}
[data-testid="stSidebar"] [data-testid="stBaseButton-secondary"]{
  background:rgba(255,255,255,.06) !important;
  color:#e4f4ea !important;
  border:1px solid rgba(255,255,255,.08) !important;
}
[data-testid="stSidebar"] [data-testid="stBaseButton-secondary"]:hover{
  background:rgba(255,255,255,.14) !important;
  border-color:rgba(255,255,255,.2) !important;
  color:#ffffff !important;
  transform:translateX(3px);
}
[data-testid="stSidebar"] [data-testid="stBaseButton-primary"]{
  background:linear-gradient(135deg,#22c55e,#16a34a) !important;
  color:#ffffff !important;
  border:1px solid rgba(255,255,255,.24) !important;
  box-shadow:0 8px 20px rgba(34,197,94,.35) !important;
}
[data-testid="stSidebar"] [data-testid="stBaseButton-primary"] *{color:#ffffff !important;}

.ag-tip{
  background:rgba(255,255,255,.06);
  border:1px solid rgba(255,255,255,.10);
  border-radius:14px;
  padding:.85rem;
  margin-top:1.4rem;
  display:flex;gap:.65rem;align-items:flex-start;
}
.ag-tip-icon{
  width:30px;height:30px;border-radius:8px;
  background:rgba(245,158,11,.22);color:#fbbf24;
  display:grid;place-items:center;flex:0 0 auto;
}
.ag-tip b{display:block;font-size:.82rem;color:#fef3c7;margin-bottom:.15rem;}
.ag-tip p{margin:0;font-size:.76rem;line-height:1.45;color:#c9e7d5 !important;}

.ag-side-foot{
  display:flex;align-items:center;gap:.45rem;
  font-size:.72rem;color:#8abfa1 !important;
  padding:.7rem .2rem .2rem;
  border-top:1px solid rgba(255,255,255,.08);
  margin-top:1rem;
}

/* ---------- hero ---------- */
.ag-hero{
  background:linear-gradient(135deg,#0c4427 0%,#135d36 60%,#197444 100%);
  border-radius:24px;
  padding:2rem 2.25rem;
  color:#ffffff;
  position:relative;
  overflow:hidden;
  box-shadow:var(--ag-shadow-md);
  margin-bottom:1.5rem;
}
.ag-hero::after{
  content:"";
  position:absolute;
  right:-60px;top:-60px;
  width:280px;height:280px;
  background:radial-gradient(circle,rgba(74,222,128,.28),transparent 70%);
  border-radius:50%;
  pointer-events:none;
}
.ag-hero-badge{
  display:inline-flex;align-items:center;gap:.4rem;
  font-size:.75rem;font-weight:700;letter-spacing:.05em;text-transform:uppercase;
  background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.2);
  padding:.3rem .65rem;border-radius:999px;color:#dcfce7;margin-bottom:.75rem;
}
.ag-hero h1{
  font-size:1.85rem;font-weight:800;letter-spacing:-.015em;
  color:#ffffff;margin:0 0 .4rem;line-height:1.2;
}
.ag-hero p{
  margin:0;font-size:1.02rem;color:#d1fae5;max-width:680px;line-height:1.5;
}
.ag-hero-chips{
  display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1.1rem;
}
.ag-chip{
  display:inline-flex;align-items:center;gap:.35rem;
  font-size:.76rem;font-weight:600;
  background:rgba(0,0,0,.22);border:1px solid rgba(255,255,255,.12);
  padding:.28rem .65rem;border-radius:8px;color:#e6f8ed;
}

/* ---------- section header ---------- */
.ag-section{
  display:flex;align-items:center;gap:.65rem;margin:1.8rem 0 .9rem;
}
.ag-section-icon{
  width:36px;height:36px;border-radius:10px;
  display:grid;place-items:center;
  background:var(--ag-primary-soft);color:var(--ag-primary);
  flex:0 0 auto;
}
.ag-section h2{
  font-size:1.15rem;font-weight:800;margin:0;letter-spacing:-.01em;color:var(--ag-text);
}
.ag-section p{margin:0;font-size:.82rem;color:var(--ag-muted);}

/* ---------- grids ---------- */
.ag-grid{display:grid;gap:.9rem;}
.ag-grid-4{grid-template-columns:repeat(auto-fit,minmax(230px,1fr));}
.ag-grid-3{grid-template-columns:repeat(auto-fit,minmax(280px,1fr));}

/* ---------- cards ---------- */
.ag-stat{
  background:var(--ag-surface);
  border:1px solid var(--ag-border);
  border-radius:var(--ag-radius);
  padding:1.15rem 1.25rem;
  box-shadow:var(--ag-shadow-sm);
  display:flex;flex-direction:column;justify-content:space-between;
  transition:transform .18s ease, box-shadow .18s ease;
}
.ag-stat:hover{transform:translateY(-3px);box-shadow:var(--ag-shadow-md);border-color:var(--ag-border-hover);}
.ag-stat-top{display:flex;align-items:center;justify-content:space-between;margin-bottom:.55rem;}
.ag-stat-label{font-size:.84rem;font-weight:600;color:var(--ag-muted);}
.ag-stat-icon{
  width:36px;height:36px;border-radius:10px;display:grid;place-items:center;
}
.ag-stat-icon.tone-amber{background:#fef3c7;color:#d97706;}
.ag-stat-icon.tone-blue{background:#e0f2fe;color:#0284c7;}
.ag-stat-icon.tone-violet{background:#ede9fe;color:#7c3aed;}
.ag-stat-icon.tone-green{background:#dcfce7;color:#16a34a;}

.ag-stat-value{font-size:1.65rem;font-weight:800;color:var(--ag-text);letter-spacing:-.02em;line-height:1.15;}
.ag-delta{
  display:inline-flex;align-items:center;gap:.25rem;
  font-size:.76rem;font-weight:700;margin-top:.45rem;
  padding:.2rem .5rem;border-radius:6px;width:fit-content;
}
.ag-delta.up{background:#dcfce7;color:#15803d;}
.ag-delta.down{background:#fee2e2;color:#b91c1c;}
.ag-delta.neutral{background:#f1f5f9;color:#475569;}

/* ---------- responsive pictures ---------- */
.ag-picture{
  display:block;position:relative;overflow:hidden;
  width:100%;height:100%;
  background:var(--ag-surface-2);
}
.ag-picture img{
  display:block;width:100%;height:100%;
  object-fit:cover;object-position:center;
  transition:transform .5s cubic-bezier(.2,.7,.3,1);
}
.ag-picture-fallback{display:grid;place-items:center;}

/* ---------- market card ---------- */
.ag-market{
  background:var(--ag-surface);
  border:1px solid var(--ag-border);
  border-radius:var(--ag-radius);
  box-shadow:var(--ag-shadow-sm);
  overflow:hidden;
  display:flex;flex-direction:column;
  transition:transform .18s ease, box-shadow .18s ease, border-color .18s ease;
}
.ag-market:hover{transform:translateY(-4px);box-shadow:var(--ag-shadow-md);border-color:var(--ag-border-hover);}
.ag-market:hover .ag-picture img{transform:scale(1.045);}
.ag-market-media{position:relative;aspect-ratio:16/10;background:var(--ag-surface-2);}
.ag-market-media .ag-picture{position:absolute;inset:0;}
.ag-market-media::after{
  content:"";position:absolute;inset:0;pointer-events:none;
  background:linear-gradient(180deg,rgba(4,20,11,0) 42%,rgba(4,20,11,.46) 100%);
}
.ag-market-chip{
  position:absolute;left:.7rem;bottom:.7rem;z-index:2;
  display:inline-flex;align-items:center;gap:.28rem;
  padding:.22rem .55rem;border-radius:999px;
  background:rgba(255,255,255,.93);color:#14532d;
  font-size:.7rem;font-weight:700;letter-spacing:.02em;
  box-shadow:0 2px 8px rgba(4,20,11,.2);
  backdrop-filter:blur(6px);
}
.ag-market-body{padding:.95rem 1rem 1rem;display:flex;flex-direction:column;gap:.3rem;flex:1;}
.ag-market-head{display:flex;align-items:flex-start;justify-content:space-between;gap:.55rem;}
.ag-market-name{font-weight:800;font-size:1rem;color:var(--ag-text);line-height:1.3;}
.ag-market-name-alt{display:block;font-size:.76rem;font-weight:600;color:var(--ag-muted);margin-top:.1rem;}
.ag-market-price-row{display:flex;align-items:flex-end;justify-content:space-between;gap:.5rem;margin-top:.3rem;}
.ag-market-price{font-size:1.5rem;font-weight:800;color:var(--ag-text);letter-spacing:-.02em;line-height:1.05;}
.ag-market-unit{display:block;font-size:.72rem;font-weight:600;color:var(--ag-muted);margin-top:.2rem;}
.ag-market-foot{display:flex;align-items:center;gap:.55rem;margin-top:.6rem;padding-top:.55rem;border-top:1px dashed var(--ag-border);}
.ag-market-trend-label{font-size:.66rem;font-weight:700;color:var(--ag-muted);text-transform:uppercase;letter-spacing:.05em;white-space:nowrap;}
.ag-spark{width:100%;height:32px;display:block;overflow:visible;}

/* ---------- weather cards ---------- */
.ag-grid-weather{grid-template-columns:repeat(auto-fit,minmax(200px,1fr));}
.ag-grid-market{grid-template-columns:repeat(auto-fit,minmax(250px,1fr));}
.ag-weather{
  position:relative;overflow:hidden;
  background:var(--ag-surface);border:1px solid var(--ag-border);
  border-radius:var(--ag-radius);padding:1rem 1.1rem;
  box-shadow:var(--ag-shadow-sm);
  transition:transform .18s ease,box-shadow .18s ease,border-color .18s ease;
}
.ag-weather:hover{transform:translateY(-3px);box-shadow:var(--ag-shadow-md);border-color:var(--ag-border-hover);}
.ag-weather::before{
  content:"";position:absolute;right:-30px;top:-36px;width:124px;height:124px;
  border-radius:50%;background:var(--ag-weather-tint,rgba(22,163,74,.1));
}
.ag-weather.tone-amber{--ag-weather-tint:rgba(245,158,11,.14);}
.ag-weather.tone-blue{--ag-weather-tint:rgba(14,165,233,.13);}
.ag-weather.tone-violet{--ag-weather-tint:rgba(139,92,246,.13);}
.ag-weather.tone-green{--ag-weather-tint:rgba(22,163,74,.13);}
.ag-weather-head{display:flex;align-items:flex-start;justify-content:space-between;gap:.45rem;position:relative;}
.ag-weather-label{font-size:.8rem;font-weight:700;color:var(--ag-muted);line-height:1.3;}
.ag-weather-value{font-size:1.55rem;font-weight:800;color:var(--ag-text);letter-spacing:-.02em;margin-top:.18rem;line-height:1.15;}
.ag-weather-art{flex:0 0 auto;width:54px;height:54px;display:grid;place-items:center;}
.ag-weather-art svg{width:100%;height:100%;}
.ag-weather-foot{margin-top:.65rem;position:relative;}
.ag-weather .ag-delta{margin-top:0;}
.ag-illu-rays{transform-origin:48px 48px;animation:agSpin 26s linear infinite;}
.ag-illu-drops path{animation:agRainDrop 1.9s ease-in-out infinite;}
@keyframes agRainDrop{
  0%,100%{transform:translateY(-2px);opacity:.55;}
  50%{transform:translateY(4px);opacity:1;}
}

/* ---------- farm inputs & produce showcase ---------- */
.ag-showcase{display:grid;grid-template-columns:repeat(auto-fit,minmax(158px,1fr));gap:.8rem;}
.ag-showcase-card{
  background:var(--ag-surface);border:1px solid var(--ag-border);
  border-radius:14px;overflow:hidden;box-shadow:var(--ag-shadow-sm);
  transition:transform .18s ease,box-shadow .18s ease,border-color .18s ease;
}
.ag-showcase-card:hover{transform:translateY(-3px);box-shadow:var(--ag-shadow-md);border-color:var(--ag-border-hover);}
.ag-showcase-card:hover .ag-picture img{transform:scale(1.05);}
.ag-showcase-media{position:relative;aspect-ratio:4/3;background:var(--ag-surface-2);}
.ag-showcase-media .ag-picture{position:absolute;inset:0;}
.ag-showcase-body{padding:.6rem .75rem .7rem;}
.ag-showcase-body h3{margin:0;font-size:.86rem;font-weight:800;color:var(--ag-text);line-height:1.3;}
.ag-showcase-body span{display:block;font-size:.7rem;font-weight:600;color:var(--ag-muted);margin-top:.12rem;line-height:1.35;}

/* ---------- interactive paddy variety cards ---------- */
.ag-variety-grid{
  display:grid;
  grid-template-columns:repeat(3,minmax(0,1fr));
  gap:1rem;
}
.ag-variety-card{
  display:flex;flex-direction:column;
  text-decoration:none !important;color:inherit !important;
  background:var(--ag-surface);
  border:1px solid var(--ag-border);
  border-radius:var(--ag-radius);
  overflow:hidden;
  box-shadow:var(--ag-shadow-sm);
  transition:transform .2s cubic-bezier(.2,.7,.3,1),box-shadow .2s ease,border-color .2s ease;
  cursor:pointer;
}
.ag-variety-card:hover{
  transform:translateY(-4px);
  box-shadow:var(--ag-shadow-md);
  border-color:var(--ag-primary-2);
}
.ag-variety-card:focus-visible{
  outline:3px solid var(--ag-primary-2);
  outline-offset:2px;
}
.ag-variety-card:hover .ag-picture img{transform:scale(1.055);}
.ag-variety-media{
  position:relative;aspect-ratio:4/3;
  background:linear-gradient(135deg,#eaf3e8,#f7f3e3);
  overflow:hidden;
}
.ag-variety-media .ag-picture{position:absolute;inset:0;}
.ag-variety-pills{
  position:absolute;top:.6rem;left:.6rem;right:.6rem;
  display:flex;flex-wrap:wrap;gap:.35rem;pointer-events:none;
}
.ag-pill{
  display:inline-flex;align-items:center;gap:.25rem;
  padding:.2rem .55rem;border-radius:999px;
  font-size:.68rem;font-weight:700;letter-spacing:.01em;
  backdrop-filter:blur(8px);
}
.ag-pill-season{
  background:rgba(13,40,24,.78);color:#ecfdf5;
  border:1px solid rgba(255,255,255,.18);
}
.ag-pill-amber{
  background:rgba(217,119,6,.9);color:#fffbeb;
  border:1px solid rgba(255,255,255,.22);
}
.ag-pill-emerald{
  background:var(--ag-primary-soft);color:var(--ag-primary);
  border:1px solid rgba(21,128,61,.16);
}
.ag-pill-gold{
  background:#fef3c7;color:#92400e;
  border:1px solid rgba(217,119,6,.22);
}
.ag-pill-muted{
  background:var(--ag-surface-2);color:var(--ag-muted);
  border:1px solid var(--ag-border);
}
.ag-variety-body{
  padding:.85rem .95rem .9rem;
  display:flex;flex-direction:column;flex:1;gap:.3rem;
}
.ag-variety-title{
  margin:0;font-size:1rem;font-weight:800;color:var(--ag-text);line-height:1.25;
}
.ag-variety-alt{
  font-size:.76rem;font-weight:600;color:var(--ag-muted);line-height:1.25;
}
.ag-variety-sub{
  margin:.15rem 0 0;font-size:.78rem;color:var(--ag-muted);line-height:1.4;
}
.ag-variety-price-row{
  margin-top:.35rem;
  display:flex;align-items:baseline;flex-wrap:wrap;gap:.35rem .5rem;
  padding:.38rem .55rem;border-radius:10px;
  background:linear-gradient(135deg,#f0fdf4,#fefce8);
  border:1px solid rgba(21,128,61,.16);
}
.ag-variety-price{
  font-size:.94rem;font-weight:800;color:var(--ag-primary);letter-spacing:-.01em;
}
.ag-variety-price-sub{
  font-size:.7rem;font-weight:700;color:#92400e;
}
.ag-variety-foot{
  margin-top:auto;padding-top:.65rem;
  border-top:1px dashed var(--ag-border);
  display:flex;align-items:center;justify-content:space-between;gap:.5rem;
  font-size:.76rem;font-weight:700;color:var(--ag-primary);
}
.ag-variety-cta{
  display:inline-flex;align-items:center;gap:.3rem;
  transition:transform .18s ease;
}
.ag-variety-card:hover .ag-variety-cta{transform:translateX(3px);}
.ag-variety-stat-mini{
  font-size:.72rem;font-weight:600;color:var(--ag-muted);
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis;
}

/* ---------- paddy variety details view ---------- */
[class*="st-key-paddy_back_to_list"] button{
  background:var(--ag-surface) !important;
  color:var(--ag-primary) !important;
  border:1.5px solid var(--ag-border-hover) !important;
  border-radius:12px !important;
  font-weight:700 !important;
  box-shadow:var(--ag-shadow-sm) !important;
  transition:background .16s ease,border-color .16s ease,transform .16s ease,box-shadow .16s ease !important;
}
[class*="st-key-paddy_back_to_list"] button p,
[class*="st-key-paddy_back_to_list"] button span{
  color:var(--ag-primary) !important;
  font-weight:700 !important;
}
[class*="st-key-paddy_back_to_list"] button:hover{
  background:var(--ag-primary-soft) !important;
  border-color:var(--ag-primary) !important;
  transform:translateX(-2px);
  box-shadow:var(--ag-shadow-md) !important;
}
.ag-vd-hero{
  display:grid;
  grid-template-columns:minmax(0,1.08fr) minmax(0,1fr);
  gap:1.4rem;
  background:linear-gradient(135deg,#ffffff 0%,#f7fbf5 65%,#fdf9ec 100%);
  border:1px solid var(--ag-border);
  border-radius:var(--ag-radius-lg);
  padding:1.25rem;
  box-shadow:var(--ag-shadow-md);
  margin-top:.35rem;
}
.ag-vd-media-wrap{
  position:relative;border-radius:16px;overflow:hidden;
  aspect-ratio:4/3;background:var(--ag-surface-2);
  border:1px solid var(--ag-border);
}
.ag-vd-media-wrap .ag-picture{position:absolute;inset:0;}
.ag-vd-photo-tag{
  position:absolute;bottom:.7rem;left:.7rem;
  display:inline-flex;align-items:center;gap:.35rem;
  padding:.28rem .68rem;border-radius:999px;
  font-size:.72rem;font-weight:700;
  background:rgba(13,40,24,.82);color:#ecfdf5;
  backdrop-filter:blur(8px);
}
.ag-vd-photo-note{
  margin:.55rem 0 0;font-size:.75rem;color:var(--ag-muted);line-height:1.45;
  display:flex;align-items:flex-start;gap:.38rem;
}
.ag-vd-info{display:flex;flex-direction:column;gap:.7rem;justify-content:center;}
.ag-vd-badges{display:flex;flex-wrap:wrap;gap:.4rem;}
.ag-vd-title{
  margin:0;font-size:clamp(1.45rem,2.4vw,1.95rem);
  font-weight:800;color:var(--ag-text);line-height:1.18;letter-spacing:-.02em;
}
.ag-vd-subtitle-name{
  font-size:.98rem;font-weight:700;color:var(--ag-primary);margin-top:.1rem;
}
.ag-vd-origin{
  display:flex;align-items:center;gap:.4rem;
  font-size:.82rem;color:var(--ag-muted);font-weight:600;
}
.ag-vd-lead{
  margin:.15rem 0 0;font-size:.92rem;color:var(--ag-text);line-height:1.6;
}
.ag-vd-kpis{
  display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.65rem;
  margin-top:.3rem;
}
.ag-vd-kpi{
  background:var(--ag-surface);
  border:1px solid var(--ag-border);
  border-radius:12px;padding:.65rem .75rem;
  box-shadow:var(--ag-shadow-sm);
}
.ag-vd-kpi-price{
  background:linear-gradient(135deg,#f0fdf4,#fefce8);
  border-color:rgba(21,128,61,.24);
}
.ag-vd-kpi-price .ag-vd-kpi-v{color:var(--ag-primary);}
.ag-vd-kpi-sub{
  margin-top:.14rem;font-size:.72rem;font-weight:700;color:#92400e;
}
.ag-vd-kpi-k{
  display:flex;align-items:center;gap:.3rem;
  font-size:.7rem;font-weight:700;color:var(--ag-muted);
}
.ag-vd-kpi-v{
  margin-top:.22rem;font-size:.9rem;font-weight:800;color:var(--ag-text);line-height:1.25;
}
.ag-vd-kpi-v.is-empty{font-weight:600;color:var(--ag-muted);font-size:.78rem;}

.ag-vd-spec-grid{
  display:grid;
  grid-template-columns:repeat(2,minmax(0,1fr));
  gap:.9rem;
}
.ag-vd-card{
  background:var(--ag-surface);
  border:1px solid var(--ag-border);
  border-radius:var(--ag-radius);
  padding:1rem 1.1rem;
  box-shadow:var(--ag-shadow-sm);
  display:flex;flex-direction:column;gap:.45rem;
}
.ag-vd-card-head{
  display:flex;align-items:center;justify-content:space-between;gap:.5rem;flex-wrap:wrap;
}
.ag-vd-card-title{
  display:flex;align-items:center;gap:.48rem;
  margin:0;font-size:.94rem;font-weight:800;color:var(--ag-text);
}
.ag-vd-card-icon{
  width:30px;height:30px;border-radius:9px;flex-shrink:0;
  display:grid;place-items:center;
  background:var(--ag-primary-soft);color:var(--ag-primary);
}
.ag-vd-card-icon.gold{background:#fef3c7;color:#b45309;}
.ag-vd-card-body{
  margin:0;font-size:.86rem;color:var(--ag-text);line-height:1.62;
}
.ag-vd-card-body.is-empty{color:var(--ag-muted);font-style:italic;}

/* ---------- paddy photo gallery ---------- */
.ag-vd-gallery{
  display:grid;
  grid-template-columns:repeat(4,minmax(0,1fr));
  gap:.85rem;
}
.ag-vd-gal-item{
  background:var(--ag-surface);
  border:1px solid var(--ag-border);
  border-radius:14px;overflow:hidden;
  box-shadow:var(--ag-shadow-sm);
  transition:transform .18s ease,box-shadow .18s ease,border-color .18s ease;
}
.ag-vd-gal-item:hover{
  transform:translateY(-3px);
  box-shadow:var(--ag-shadow-md);
  border-color:var(--ag-border-hover);
}
.ag-vd-gal-item:hover .ag-picture img{transform:scale(1.045);}
.ag-vd-gal-media{position:relative;aspect-ratio:4/3;background:var(--ag-surface-2);overflow:hidden;}
.ag-vd-gal-media .ag-picture{position:absolute;inset:0;}
.ag-vd-gal-cap{padding:.6rem .7rem .68rem;}
.ag-vd-gal-kind{
  display:inline-block;font-size:.64rem;font-weight:700;
  color:var(--ag-primary);background:var(--ag-primary-soft);
  padding:.12rem .45rem;border-radius:999px;margin-bottom:.3rem;
}
.ag-vd-gal-kind.cult{color:#92400e;background:#fef3c7;}
.ag-vd-gal-text{
  margin:0;font-size:.75rem;font-weight:600;color:var(--ag-text);line-height:1.38;
}

.ag-vd-sources{
  margin-top:1.1rem;padding:.75rem 1rem;
  background:var(--ag-surface);border:1px solid var(--ag-border);
  border-radius:12px;display:flex;flex-wrap:wrap;align-items:center;gap:.55rem;
  font-size:.78rem;color:var(--ag-muted);
}
.ag-vd-sources a{
  color:var(--ag-primary);font-weight:700;text-decoration:none;
  padding:.18rem .55rem;border-radius:999px;background:var(--ag-primary-soft);
}
.ag-vd-sources a:hover{text-decoration:underline;}

/* ---------- dynamic ML recommender & probability bars ---------- */
.ag-ml-rec-grid{
  display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:1rem;
}
.ag-ml-rec-card{
  display:flex;flex-direction:column;
  text-decoration:none !important;color:inherit !important;
  background:var(--ag-surface);border:1.5px solid var(--ag-border);
  border-radius:var(--ag-radius);overflow:hidden;
  box-shadow:var(--ag-shadow-sm);
  transition:transform .2s ease,box-shadow .2s ease,border-color .2s ease;
}
.ag-ml-rec-card.ag-ml-rec-top{
  border-color:var(--ag-primary-2);
  box-shadow:0 10px 28px rgba(21,128,61,.13);
}
.ag-ml-rec-card:hover{
  transform:translateY(-4px);box-shadow:var(--ag-shadow-md);
  border-color:var(--ag-primary);
}
.ag-ml-rec-card:hover .ag-picture img{transform:scale(1.05);}
.ag-ml-rec-media{position:relative;aspect-ratio:4/3;background:var(--ag-surface-2);overflow:hidden;}
.ag-ml-rec-media .ag-picture{position:absolute;inset:0;}
.ag-ml-rank-pill{
  position:absolute;top:.6rem;left:.6rem;
  padding:.22rem .6rem;border-radius:999px;font-size:.68rem;font-weight:800;
  background:rgba(13,40,24,.84);color:#ecfdf5;backdrop-filter:blur(8px);
}
.ag-ml-score-pill{
  position:absolute;top:.6rem;right:.6rem;
  display:inline-flex;align-items:center;gap:.25rem;
  padding:.22rem .58rem;border-radius:999px;font-size:.7rem;font-weight:800;
  background:rgba(21,128,61,.92);color:#ffffff;
}
.ag-ml-rec-body{padding:.85rem .95rem .9rem;display:flex;flex-direction:column;flex:1;gap:.35rem;}
.ag-ml-rec-metrics{
  display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:.5rem;
  margin-top:.35rem;padding:.5rem .6rem;border-radius:10px;
  background:var(--ag-bg);border:1px solid var(--ag-border);
}
.ag-ml-rec-metrics span{display:block;font-size:.66rem;font-weight:700;color:var(--ag-muted);}
.ag-ml-rec-metrics strong{font-size:.86rem;font-weight:800;color:var(--ag-text);}
.ag-ml-rec-price{
  font-size:.8rem;font-weight:800;color:var(--ag-primary);
  padding:.28rem .52rem;border-radius:8px;
  background:linear-gradient(135deg,#f0fdf4,#fefce8);
  border:1px solid rgba(21,128,61,.16);
}
.ag-ml-panel{
  background:var(--ag-surface);border:1px solid var(--ag-border);
  border-radius:var(--ag-radius);padding:.95rem 1.05rem;box-shadow:var(--ag-shadow-sm);
}
.ag-ml-panel-head{
  display:flex;align-items:center;gap:.45rem;
  font-size:.86rem;font-weight:800;color:var(--ag-text);margin-bottom:.65rem;
}
.ag-ml-bars{display:flex;flex-direction:column;gap:.55rem;}
.ag-ml-bar-head{
  display:flex;justify-content:space-between;align-items:center;
  font-size:.78rem;font-weight:600;color:var(--ag-text);margin-bottom:.22rem;
}
.ag-ml-bar-track{
  height:8px;border-radius:999px;background:var(--ag-surface-2);overflow:hidden;
}
.ag-ml-bar-fill{
  height:100%;border-radius:999px;
  background:linear-gradient(90deg,#16a34a,#15803d);
}
.ag-ml-bar-fill.muted{background:linear-gradient(90deg,#94a3b8,#64748b);}
.ag-ml-adv-meta{
  display:flex;flex-wrap:wrap;align-items:center;gap:.45rem;margin-bottom:.55rem;
}

/* ---------- image credits ---------- */
.ag-credits{margin:1.6rem 0 .4rem;border-top:1px solid var(--ag-border);padding-top:.8rem;font-size:.76rem;color:var(--ag-muted);}
.ag-credits summary{cursor:pointer;font-weight:700;color:var(--ag-muted);list-style:none;display:flex;align-items:center;gap:.4rem;}
.ag-credits summary::-webkit-details-marker{display:none;}
.ag-credits summary::before{
  content:"+";display:inline-grid;place-items:center;width:18px;height:18px;border-radius:6px;
  background:var(--ag-surface-2);color:var(--ag-primary);font-weight:800;
}
.ag-credits[open] summary::before{content:"–";}
.ag-credits ul{list-style:none;margin:.6rem 0 0;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:.35rem .9rem;}
.ag-credits li{display:flex;flex-direction:column;gap:.05rem;line-height:1.4;}
.ag-credit-name a{color:var(--ag-text);text-decoration:none;font-weight:600;}
.ag-credit-name a:hover{text-decoration:underline;}
.ag-credit-meta{font-size:.7rem;color:var(--ag-muted);}
.ag-credit-meta a{color:var(--ag-primary);text-decoration:none;}
.ag-credits p{margin:.6rem 0 0;font-size:.7rem;}

/* ---------- insights ---------- */
.ag-insight{
  background:linear-gradient(180deg,#ffffff 0%,#f8faf8 100%);
  border:1px solid var(--ag-border);
  border-radius:var(--ag-radius);
  padding:1.15rem 1.3rem;
  height:100%;
  display:flex;flex-direction:column;justify-content:center;
}
.ag-insight-head{display:flex;align-items:center;gap:.45rem;font-weight:800;font-size:.92rem;color:#166534;margin-bottom:.65rem;}
.ag-insight-list{margin:0;padding:0;list-style:none;display:flex;flex-direction:column;gap:.55rem;}
.ag-insight-list li{
  display:flex;align-items:flex-start;gap:.55rem;
  font-size:.85rem;line-height:1.45;color:var(--ag-text);
}
.ag-li-icon{
  flex:0 0 auto;margin-top:.15rem;width:18px;height:18px;
  display:grid;place-items:center;color:#16a34a;
}

/* ---------- alerts ---------- */
.ag-alert{
  border-radius:14px;padding:.85rem 1.05rem;
  display:flex;align-items:flex-start;gap:.65rem;margin:.9rem 0;
  font-size:.88rem;line-height:1.48;
}
.ag-alert b{display:block;font-weight:800;margin-bottom:.15rem;}
.ag-alert-icon{flex:0 0 auto;margin-top:.15rem;}
.ag-alert.info{background:#ecfdf5;border:1px solid #a7f3d0;color:#065f46;}
.ag-alert.info .ag-alert-icon{color:#059669;}
.ag-alert.warning{background:#fffbeb;border:1px solid #fde68a;color:#92400e;}
.ag-alert.warning .ag-alert-icon{color:#d97706;}
.ag-alert.error{background:#fef2f2;border:1px solid #fecaca;color:#991b1b;}
.ag-alert.error .ag-alert-icon{color:#dc2626;}
.ag-alert.success{background:#f0fdf4;border:1px solid #bbf7d0;color:#166534;}
.ag-alert.success .ag-alert-icon{color:#16a34a;}

/* ---------- empty state ---------- */
.ag-empty{
  text-align:center;padding:2.2rem 1.5rem;
  background:var(--ag-surface);border:1.5px dashed var(--ag-border);
  border-radius:var(--ag-radius);margin:.8rem 0;
}
.ag-empty-icon{
  width:52px;height:52px;border-radius:16px;
  background:var(--ag-surface-2);color:var(--ag-primary);
  display:grid;place-items:center;margin:0 auto .8rem;
}
.ag-empty h3{font-size:1.05rem;font-weight:800;margin:0 0 .3rem;color:var(--ag-text);}
.ag-empty p{font-size:.85rem;color:var(--ag-muted);margin:0;max-width:440px;margin:0 auto;}

/* ==========================================================================
   AI ASSISTANT: SIRI-INSPIRED VOICE INTERACTIVE HERO (CONCEPT 1)
   ========================================================================== */
.ag-ai-center-card{
  background:linear-gradient(135deg,rgba(22,163,74,0.08) 0%,rgba(6,182,212,0.05) 50%,rgba(245,158,11,0.06) 100%),var(--ag-surface);
  border:1px solid var(--ag-border);
  border-radius:var(--ag-radius-lg);
  padding:2rem 1.75rem;
  text-align:center;
  box-shadow:var(--ag-shadow-sm);
  display:flex;flex-direction:column;align-items:center;
  margin-bottom:1.4rem;
  position:relative;
  overflow:hidden;
}

.ag-ai-center-card::before{
  content:"";
  position:absolute;top:-40%;
  width:350px;height:350px;
  background:radial-gradient(circle,rgba(22,163,74,0.15) 0%,transparent 70%);
  pointer-events:none;
}

.ag-ai-orb-wrap{
  position:relative;
  width:130px;height:130px;
  margin:10px auto 18px;
  display:grid;place-items:center;
}

.ag-ai-orb{
  width:95px;height:95px;
  border-radius:50%;
  background:radial-gradient(circle at 35% 35%, #86efac, #16a34a 40%, #0d9488 75%, #0284c7 100%);
  box-shadow:0 0 35px rgba(22,163,74,.5), 0 0 70px rgba(13,148,136,.3), inset 0 0 16px rgba(255,255,255,.75);
  position:relative;
  animation:aiOrbFloat 3.8s ease-in-out infinite;
  transition:all .35s ease;
}

.ag-ai-ring-1{
  position:absolute;inset:-10px;
  border-radius:50%;
  border:2px dashed rgba(22,163,74,.4);
  animation:aiRingSpin 12s linear infinite;
}
.ag-ai-ring-2{
  position:absolute;inset:-20px;
  border-radius:50%;
  border:1px solid rgba(6,182,212,.28);
  animation:aiRingSpinRev 16s linear infinite;
}

/* Orb States */
.ag-ai-orb-wrap[data-state="listening"] .ag-ai-orb{
  background:radial-gradient(circle at 30% 30%, #fef08a, #f59e0b 40%, #ef4444 90%);
  box-shadow:0 0 50px rgba(245,158,11,.65), 0 0 90px rgba(239,68,68,.35);
  animation:aiOrbListen .75s ease-in-out infinite alternate;
}
.ag-ai-orb-wrap[data-state="processing"] .ag-ai-orb{
  background:radial-gradient(circle at 35% 35%, #c084fc, #8b5cf6 40%, #3b82f6 90%);
  box-shadow:0 0 55px rgba(139,92,246,.65), 0 0 100px rgba(59,130,246,.4);
  animation:aiOrbProcess 1.4s linear infinite;
}
.ag-ai-orb-wrap[data-state="speaking"] .ag-ai-orb{
  background:radial-gradient(circle at 40% 40%, #a7f3d0, #10b981 40%, #06b6d4 85%);
  box-shadow:0 0 60px rgba(16,185,129,.7), 0 0 110px rgba(6,182,212,.35);
  animation:aiOrbSpeak .6s ease-in-out infinite alternate;
}
.ag-ai-orb-wrap[data-state="error"] .ag-ai-orb{
  background:radial-gradient(circle at 35% 35%, #fecaca, #ef4444 50%, #991b1b 100%);
  box-shadow:0 0 50px rgba(239,68,68,.75);
  animation:aiOrbShake .35s ease-in-out infinite;
}

/* Audio Waveform Spectrum Bars */
.ag-wave-bars{
  display:flex;align-items:center;justify-content:center;
  gap:5px;height:32px;margin-bottom:12px;
}
.ag-wave-bar{
  width:4px;height:8px;background:var(--ag-primary);
  border-radius:999px;transition:height .15s ease;
}
.ag-wave-bars.active .ag-wave-bar:nth-child(1){animation:waveP .8s ease-in-out infinite .1s;}
.ag-wave-bars.active .ag-wave-bar:nth-child(2){animation:waveP .6s ease-in-out infinite .2s;}
.ag-wave-bars.active .ag-wave-bar:nth-child(3){animation:waveP 1.0s ease-in-out infinite .05s;}
.ag-wave-bars.active .ag-wave-bar:nth-child(4){animation:waveP .55s ease-in-out infinite .25s;}
.ag-wave-bars.active .ag-wave-bar:nth-child(5){animation:waveP .9s ease-in-out infinite .15s;}
.ag-wave-bars.active .ag-wave-bar:nth-child(6){animation:waveP .75s ease-in-out infinite .2s;}
.ag-wave-bars.active .ag-wave-bar:nth-child(7){animation:waveP .85s ease-in-out infinite .1s;}

@keyframes waveP{
  0%,100%{height:8px;opacity:.4;}
  50%{height:30px;opacity:1;}
}

.ag-ai-status-text{
  font-size:1.25rem;font-weight:800;color:var(--ag-text);margin:0 0 .3rem;letter-spacing:-.01em;
}
.ag-ai-status-sub{
  font-size:.88rem;color:var(--ag-muted);max-width:520px;margin:0 auto 1rem;line-height:1.45;
}

/* ---------- interactive inputs ---------- */
.ag-input-head{
  display:flex;align-items:center;gap:.45rem;
  font-size:.82rem;font-weight:700;color:var(--ag-muted);
  text-transform:uppercase;letter-spacing:.04em;margin-bottom:.45rem;
}
.ag-suggest-label{
  font-size:.8rem;font-weight:700;color:var(--ag-muted);
  margin:1.1rem 0 .4rem;text-transform:uppercase;letter-spacing:.04em;
}

/* Primary buttons styling */
div.stButton > button[kind="primary"],
button[data-testid="stBaseButton-primary"]{
  background:linear-gradient(135deg,#16a34a,#15803d) !important;
  color:#ffffff !important;
  font-weight:700 !important;
  font-size:1rem !important;
  border-radius:12px !important;
  padding:.7rem 1.4rem !important;
  border:0 !important;
  box-shadow:0 8px 20px rgba(22,163,74,.28) !important;
  transition:all .18s ease !important;
}
div.stButton > button[kind="primary"]:hover,
button[data-testid="stBaseButton-primary"]:hover{
  transform:translateY(-2px);
  box-shadow:0 12px 26px rgba(22,163,74,.38) !important;
}

/* Advisory result presentation */
.ag-answer{
  background:linear-gradient(180deg,#ffffff 0%,#f7fbf6 100%);
  border:1px solid #bfe0c2;
  border-radius:var(--ag-radius);
  padding:1.4rem;
  margin:1rem 0;
  display:flex;gap:1rem;align-items:flex-start;
  box-shadow:var(--ag-shadow-sm);
}
.ag-answer-icon{
  width:42px;height:42px;border-radius:12px;
  background:#dcfce7;color:#15803d;
  display:grid;place-items:center;flex:0 0 auto;
}
.ag-answer p{margin:0 0 .7rem;font-size:.95rem;line-height:1.6;color:var(--ag-text);}
.ag-answer p:last-child{margin-bottom:0;}
.ag-audio-label{
  display:flex;align-items:center;gap:.4rem;
  font-size:.82rem;font-weight:700;color:#166534;
  margin:.7rem 0 .3rem;
}

/* ---------- diagnosis card ---------- */
.ag-result{
  background:var(--ag-surface);border:1px solid var(--ag-border);border-radius:var(--ag-radius);
  padding:1.2rem;box-shadow:var(--ag-shadow-sm);
}
.ag-result-head{display:flex;align-items:center;justify-content:space-between;gap:1rem;}
.ag-result-eyebrow{
  font-size:.7rem;font-weight:700;text-transform:uppercase;letter-spacing:.09em;
  color:var(--ag-muted);margin-bottom:.2rem;
}
.ag-result-title{font-size:1.2rem;font-weight:800;margin:0 0 .5rem;color:var(--ag-text);line-height:1.25;}
.ag-status{
  display:inline-flex;align-items:center;gap:.4rem;font-weight:700;font-size:.78rem;
  padding:.34rem .68rem;border-radius:999px;
}
.ag-status.healthy{background:#dcfce7;color:#15803d;}
.ag-status.infected{background:#fee2e2;color:#b91c1c;}
.ag-conf-ring{position:relative;flex:0 0 auto;}
.ag-conf-ring svg{transform:rotate(-90deg);display:block;}
.ag-conf-ring .pct{
  position:absolute;inset:0;display:grid;place-items:center;
  font-weight:800;font-size:1.02rem;color:var(--ag-text);
}
.ag-result-grid{
  display:grid;grid-template-columns:1fr 1fr;gap:.7rem;margin:1rem 0 .4rem;
}
.ag-k{
  display:block;font-size:.72rem;font-weight:700;text-transform:uppercase;
  letter-spacing:.06em;color:var(--ag-muted);margin-bottom:.2rem;
}
.ag-v{font-size:.95rem;font-weight:700;color:var(--ag-text);}
.ag-result-block{margin:.7rem 0;}
.ag-result-block p{margin:0;font-size:.9rem;line-height:1.55;color:var(--ag-muted);}

/* ---------- dealer cards ---------- */
.ag-dealer{
  background:var(--ag-surface);border:1px solid var(--ag-border);border-radius:var(--ag-radius);
  padding:1.15rem;box-shadow:var(--ag-shadow-sm);height:100%;
  transition:transform .18s ease, box-shadow .18s ease, border-color .18s ease;
  display:flex;flex-direction:column;justify-content:space-between;
}
.ag-dealer:hover{transform:translateY(-4px);box-shadow:var(--ag-shadow-md);border-color:#bfe0c2;}
.ag-dealer-top{display:flex;align-items:center;justify-content:space-between;margin-bottom:.7rem;}
.ag-dealer-logo{
  width:42px;height:42px;border-radius:12px;display:grid;place-items:center;
  background:var(--ag-primary-soft);color:var(--ag-primary);
}
.ag-verified{
  display:inline-flex;align-items:center;gap:.28rem;font-size:.7rem;font-weight:700;
  color:#15803d;background:#dcfce7;padding:.28rem .55rem;border-radius:999px;
}
.ag-dealer-name{font-weight:800;font-size:1.05rem;margin:0 0 .6rem;color:var(--ag-text);line-height:1.3;}
.ag-dealer-row{
  display:flex;align-items:flex-start;gap:.5rem;font-size:.88rem;color:var(--ag-muted);
  margin:.42rem 0;line-height:1.45;
}
.ag-dealer-row svg{flex:0 0 auto;margin-top:.08rem;color:#16a34a;}
.ag-dealer a{color:var(--ag-primary);font-weight:600;text-decoration:none;}
.ag-dealer a:hover{text-decoration:underline;}

.ag-result-count{
  display:inline-flex;align-items:center;gap:.42rem;font-size:.84rem;font-weight:700;
  color:#166534;background:#dcfce7;border-radius:999px;padding:.36rem .7rem;margin:.2rem 0 .8rem;
}

/* ---------- media / charts / uploader ---------- */
[data-testid="stImage"] img{
  border-radius:16px;border:1px solid var(--ag-border);
  box-shadow:var(--ag-shadow-sm);width:100%;object-fit:cover;
}
[data-testid="stVegaLiteChart"], [data-testid="stArrowVegaLiteChart"]{
  background:var(--ag-surface);border:1px solid var(--ag-border);
  border-radius:var(--ag-radius);padding:.7rem .8rem .25rem;
  box-shadow:var(--ag-shadow-sm);overflow:hidden;
}
[data-testid="stFileUploaderDropzone"]{
  background:linear-gradient(180deg,#ffffff 0%,#f4faf3 100%);
  border:1.5px dashed #bfe0c2;
  border-radius:18px;
  padding:1.15rem;
  transition:border-color .2s ease, box-shadow .2s ease, background .2s ease;
}
[data-testid="stFileUploaderDropzone"]:hover{
  border-color:#16a34a;
  box-shadow:0 0 0 4px rgba(22,163,74,.10);
  background:#f7fdf6;
}
[data-testid="stFileUploaderDropzone"] button{
  background:linear-gradient(135deg,#22c55e,#15803d) !important;
  color:#fff !important;
  border:0 !important;
  border-radius:10px !important;
  font-weight:700 !important;
}
[data-testid="stSpinner"] svg{color:var(--ag-primary) !important;}

/* ==========================================================================
   SIDEBAR PICKER: LANGUAGE DROPDOWN
   ========================================================================== */
.ag-picker-label{
  display:flex;align-items:center;gap:.4rem;
  font-size:.72rem;font-weight:700;letter-spacing:.04em;text-transform:uppercase;
  color:#9fd0b1;margin:.95rem 0 .4rem;padding-left:.15rem;line-height:1.4;
}
.ag-picker-label svg{color:#6ee7a0;flex:0 0 auto;}

/* Trigger field (custom st.button) */
[data-testid="stSidebar"] [class*="st-key-lang_trigger"] button{
  background:rgba(255,255,255,.07) !important;
  border:1px solid rgba(255,255,255,.14) !important;
  color:#f0fbf4 !important;
  font-weight:700 !important;
  font-size:.95rem !important;
  padding:.72rem .95rem !important;
  border-radius:12px !important;
  min-height:2.85rem !important;
  box-shadow:0 2px 8px rgba(0,0,0,.14) !important;
  transition:background .18s ease,border-color .18s ease,box-shadow .18s ease,transform .18s ease !important;
}
[data-testid="stSidebar"] [class*="st-key-lang_trigger"] button:hover{
  background:rgba(255,255,255,.13) !important;
  border-color:rgba(74,222,128,.55) !important;
  box-shadow:0 0 0 3px rgba(34,197,94,.14) !important;
  transform:none !important;
}
[data-testid="stSidebar"] [class*="st-key-lang_trigger"] button p{
  font-size:.95rem !important;font-weight:700 !important;color:#f0fbf4 !important;
  white-space:nowrap;overflow:hidden;text-overflow:ellipsis;
}
[data-testid="stSidebar"] [class*="st-key-lang_trigger"] button::after{
  content:"";width:7px;height:7px;margin-left:auto;flex:0 0 auto;
  border-right:2px solid #8fd6a8;border-bottom:2px solid #8fd6a8;
  transform:rotate(45deg) translateY(-2px);
  transition:transform .2s ease;
}

/* Expanding panel */
[data-testid="stVerticalBlock"][class*="st-key-lang_panel"]{
  background:rgba(255,255,255,.055);
  border:1px solid rgba(255,255,255,.11);
  border-radius:14px;
  padding:.55rem .55rem .45rem;
  margin-top:.15rem;
  box-shadow:inset 0 1px 0 rgba(255,255,255,.05),0 10px 26px rgba(0,0,0,.18);
  animation:agPickerIn .22s cubic-bezier(.2,.8,.2,1) both;
}
/* The panel stays in the DOM so the sidebar layout never shifts (a shift
   reloads the district-picker iframe). CSS alone hides it while closed. */
[data-testid="stSidebar"]:has(.ag-lang-panel-closed) [class*="st-key-lang_panel"]{
  display:none !important;
}
[data-testid="stSidebar"]:has(.ag-lang-panel-open) [class*="st-key-lang_trigger"] button::after{
  transform:rotate(-135deg) translateY(2px);
}
.ag-lang-panel-state{display:none;}
[class*="st-key-lang_panel"][data-testid="stVerticalBlock"],
[class*="st-key-lang_panel"] [data-testid="stVerticalBlock"]{gap:.3rem !important;}

@keyframes agPickerIn{
  from{opacity:0;transform:translateY(-6px) scale(.985);}
  to{opacity:1;transform:none;}
}

/* Option rows */
[data-testid="stSidebar"] [class*="st-key-lang_opt_"] button{
  justify-content:flex-start !important;
  text-align:left !important;
  gap:.55rem !important;
  padding:.5rem .65rem !important;
  border-radius:10px !important;
  font-size:.9rem !important;
  font-weight:600 !important;
  min-height:2.35rem !important;
  box-shadow:none !important;
  transform:none !important;
  transition:background .16s ease,border-color .16s ease,transform .16s ease,box-shadow .16s ease !important;
}
[data-testid="stSidebar"] [class*="st-key-lang_opt_"] button p{
  font-size:.9rem !important;font-weight:600 !important;line-height:1.35 !important;
  text-align:left !important;
}
[data-testid="stSidebar"] [class*="st-key-lang_opt_"] button[data-testid="stBaseButton-secondary"]{
  background:rgba(255,255,255,.035) !important;
  border:1px solid transparent !important;
  color:#dcefe3 !important;
}
[data-testid="stSidebar"] [class*="st-key-lang_opt_"] button[data-testid="stBaseButton-secondary"]:hover{
  background:rgba(255,255,255,.13) !important;
  border-color:rgba(74,222,128,.35) !important;
  transform:translateX(2px) !important;
}
[data-testid="stSidebar"] [class*="st-key-lang_opt_"] button[data-testid="stBaseButton-primary"]{
  background:linear-gradient(135deg,#22c55e,#15803d) !important;
  border:1px solid rgba(255,255,255,.22) !important;
  color:#ffffff !important;
  box-shadow:0 6px 16px rgba(34,197,94,.28) !important;
}
[data-testid="stSidebar"] [class*="st-key-lang_opt_"] button[data-testid="stBaseButton-primary"] p{
  color:#ffffff !important;font-weight:700 !important;
}
[data-testid="stSidebar"] [class*="st-key-lang_opt_"] button[data-testid="stBaseButton-primary"]:hover{
  transform:translateX(2px) !important;
  box-shadow:0 8px 20px rgba(34,197,94,.38) !important;
}

/* ---------- responsive ---------- */
@media (max-width:960px){
  .ag-variety-grid,.ag-ml-rec-grid{grid-template-columns:repeat(2,minmax(0,1fr));}
  .ag-vd-hero{grid-template-columns:1fr;}
  .ag-vd-gallery{grid-template-columns:repeat(2,minmax(0,1fr));}
}

@media (max-width:720px){
  .ag-hero{padding:1.5rem 1.25rem;border-radius:20px;}
  .ag-hero p{font-size:.92rem;}
  .ag-section{margin:1.5rem 0 .8rem;}
  .ag-result-grid{grid-template-columns:1fr;}
  .ag-result-head{flex-direction:column;align-items:flex-start;}
  .ag-stat-value{font-size:1.45rem;}
  .ag-grid-market{grid-template-columns:1fr;}
  .ag-showcase{grid-template-columns:repeat(2,minmax(0,1fr));gap:.65rem;}
  .ag-variety-grid{grid-template-columns:repeat(2,minmax(0,1fr));gap:.7rem;}
  .ag-vd-spec-grid{grid-template-columns:1fr;}
  .ag-vd-kpis{grid-template-columns:1fr;}
  .ag-market-price{font-size:1.35rem;}
  .ag-weather-art{width:46px;height:46px;}
  [data-testid="stSidebar"] [class*="st-key-lang_opt_"] button{min-height:2.65rem !important;font-size:.95rem !important;}
  [data-testid="stSidebar"] [class*="st-key-lang_opt_"] button p{font-size:.95rem !important;}
  [data-testid="stSidebar"] [class*="st-key-lang_trigger"] button{min-height:3rem !important;}
}

@media (max-width:560px){
  .ag-grid-weather{grid-template-columns:repeat(2,minmax(0,1fr));gap:.65rem;}
  .ag-weather{padding:.8rem .85rem;}
  .ag-weather-value{font-size:1.22rem;}
  .ag-weather-art{width:38px;height:38px;}
  .ag-weather-label{font-size:.72rem;}
  .ag-weather .ag-delta{font-size:.66rem;padding:.15rem .4rem;}
  .ag-showcase-body h3{font-size:.8rem;}
  .ag-showcase-body span{font-size:.66rem;}
  .ag-variety-grid,.ag-ml-rec-grid{grid-template-columns:1fr;}
  .ag-vd-gallery{grid-template-columns:1fr;}
  .ag-vd-hero{padding:.9rem;}
}

/* Respect the visitor's motion preference: keep the artwork, drop movement. */
@media (prefers-reduced-motion: reduce){
  .ag-illu-rays,
  .ag-illu-drops path{animation:none !important;}
  .ag-picture img,
  .ag-market:hover .ag-picture img,
  .ag-showcase-card:hover .ag-picture img,
  .ag-variety-card:hover .ag-picture img,
  .ag-vd-gal-item:hover .ag-picture img{transition:none !important;transform:none !important;}
  .ag-stat,.ag-market,.ag-weather,.ag-showcase-card,.ag-variety-card,.ag-vd-gal-item{transition:none !important;}
  .ag-stat:hover,.ag-market:hover,.ag-weather:hover,.ag-showcase-card:hover,.ag-variety-card:hover,.ag-vd-gal-item:hover{transform:none !important;}
}
"""


# ==========================================
# COMPONENT BUILDERS (WITH I18N SUPPORT)
# ==========================================
def brand(lang: str = "bn") -> str:
    name = t("brand_name", lang)
    sub = t("brand_sub", lang)
    return f"""
    <div class="ag-brand">
      <div class="ag-logo">{icon("leaf", 26)}</div>
      <div>
        <div class="ag-brand-name">{name}</div>
        <div class="ag-brand-sub">{sub}</div>
      </div>
    </div>
    """


def sidebar_tip(lang: str = "bn") -> str:
    title = t("sidebar_tip_title", lang)
    body = t("sidebar_tip_body", lang)
    return f"""
    <div class="ag-tip">
      <div class="ag-tip-icon">{icon("lightbulb", 17)}</div>
      <div>
        <b>{title}</b>
        <p>{body}</p>
      </div>
    </div>
    """


def sidebar_footer(lang: str = "bn") -> str:
    foot = t("sidebar_footer", lang)
    return (
        '<div class="ag-side-foot">'
        + icon("shield-check", 14)
        + f"<span>{foot}</span></div>"
    )


def hero(badge_icon: str, badge_text: str, title: str, subtitle: str, chips=()) -> str:
    chips_html = ""
    if chips:
        chips_html = '<div class="ag-hero-chips">' + "".join(
            f'<span class="ag-chip">{icon(ci, 14)} {ct}</span>' for ci, ct in chips
        ) + "</div>"
    return f"""
    <section class="ag-hero">
      <span class="ag-hero-badge">{icon(badge_icon, 14)} {badge_text}</span>
      <h1>{title}</h1>
      <p>{subtitle}</p>
      {chips_html}
    </section>
    """


def section(icon_name: str, title: str, subtitle: str = "") -> str:
    sub = f"<p>{subtitle}</p>" if subtitle else ""
    return (
        '<div class="ag-section">'
        f'<div class="ag-section-icon">{icon(icon_name, 20)}</div>'
        f"<div><h2>{title}</h2>{sub}</div></div>"
    )


def picker_label(icon_name: str, title: str) -> str:
    """Small uppercase label that sits above a sidebar picker."""
    return (
        '<div class="ag-picker-label">'
        f"{icon(icon_name, 14)}<span>{title}</span></div>"
    )


def stat_card(
    icon_name: str,
    label: str,
    value: str,
    delta: str,
    delta_tone: str = "neutral",
    tone: str = "green",
    hint: str = "",
) -> str:
    arrow = ""
    if delta_tone == "up":
        arrow = icon("trending-up", 12)
    elif delta_tone == "down":
        arrow = icon("trending-down", 12)
    hint_html = f'<div class="ag-stat-hint">{hint}</div>' if hint else ""
    return f"""
    <div class="ag-stat">
      <div class="ag-stat-top">
        <span class="ag-stat-label">{label}</span>
        <span class="ag-stat-icon tone-{tone}">{icon(icon_name, 20)}</span>
      </div>
      <div class="ag-stat-value">{value}</div>
      <span class="ag-delta {delta_tone}">{arrow}{delta}</span>
      {hint_html}
    </div>
    """


def sparkline(values, color: str = "#16a34a", width: int = 150, height: int = 34) -> str:
    """Responsive trend line with a soft area fill (no fixed pixel width)."""
    if not values:
        return ""
    lo, hi = min(values), max(values)
    span = (hi - lo) or 1
    step = width / max(1, len(values) - 1)
    coordinates = [
        (index * step, height - 4 - (value - lo) / span * (height - 8))
        for index, value in enumerate(values)
    ]
    points = " ".join(f"{x:.1f},{y:.1f}" for x, y in coordinates)
    area = f"0,{height} {points} {width},{height}"
    return (
        f'<svg class="ag-spark" viewBox="0 0 {width} {height}" '
        'preserveAspectRatio="none" aria-hidden="true" focusable="false">'
        f'<polygon points="{area}" fill="{color}" fill-opacity=".13"/>'
        f'<polyline points="{points}" fill="none" stroke="{color}" '
        'stroke-width="2.2" vector-effect="non-scaling-stroke" '
        'stroke-linecap="round" stroke-linejoin="round"/></svg>'
    )


def market_card(product: dict, lang: str = "bn") -> str:
    """Photo-led commodity card driven entirely by product metadata.

    ``product_id`` / ``category`` are resolved by :mod:`agri.media`; the card
    itself contains no image paths.
    """
    name = product.get("name_bn" if lang == "bn" else "name") or product.get(
        "name", ""
    )
    alt_name = product.get("name" if lang == "bn" else "name_bn") or ""
    price = product.get("price" if lang == "bn" else "price_en") or product.get(
        "price", ""
    )
    delta = product.get("delta" if lang == "bn" else "delta_en") or product.get(
        "delta", ""
    )
    tone = product.get("tone", "neutral")
    category = product.get("category", "")
    category_label = t(f"cat_{category}", lang) if category else ""
    color = {"up": "#16a34a", "down": "#dc2626"}.get(tone, "#64748b")
    arrow = (
        icon("trending-up", 12)
        if tone == "up"
        else icon("trending-down", 12)
        if tone == "down"
        else ""
    )
    image = picture(
        product.get("product_id"),
        category=category,
        lang=lang,
        sizes="(max-width: 640px) 92vw, (max-width: 1024px) 45vw, 280px",
    )
    chip = (
        f'<span class="ag-market-chip">{category_label}</span>'
        if category_label
        else ""
    )
    return f"""
    <article class="ag-market">
      <div class="ag-market-media">{image}{chip}</div>
      <div class="ag-market-body">
        <div class="ag-market-head">
          <div>
            <div class="ag-market-name">{name}</div>
            <span class="ag-market-name-alt">{alt_name}</span>
          </div>
        </div>
        <div class="ag-market-price-row">
          <div>
            <div class="ag-market-price">{price}</div>
            <span class="ag-market-unit">{t("unit_per_kg", lang)}</span>
          </div>
          <span class="ag-delta {tone}">{arrow}{delta}</span>
        </div>
        <div class="ag-market-foot">
          <span class="ag-market-trend-label">{t("market_trend_label", lang)}</span>
          {sparkline(product.get("trend") or [], color)}
        </div>
      </div>
    </article>
    """


def weather_card(item: dict, lang: str = "bn") -> str:
    """Weather telemetry card with a lightweight animated SVG indicator."""
    tone = item.get("tone", "green")
    delta_tone = item.get("delta_tone", "neutral")
    arrow = (
        icon("trending-up", 12)
        if delta_tone == "up"
        else icon("trending-down", 12)
        if delta_tone == "down"
        else ""
    )
    return f"""
    <article class="ag-weather tone-{tone}">
      <div class="ag-weather-head">
        <div>
          <span class="ag-weather-label">{item.get("label", "")}</span>
          <div class="ag-weather-value">{item.get("value", "")}</div>
        </div>
        <div class="ag-weather-art">{illustration(item.get("visual") or item.get("icon", "leaf"))}</div>
      </div>
      <div class="ag-weather-foot">
        <span class="ag-delta {delta_tone}">{arrow}{item.get("delta", "")}</span>
      </div>
    </article>
    """


def showcase_card(
    product_id: str,
    title: str,
    subtitle: str,
    lang: str = "bn",
    category: Optional[str] = None,
) -> str:
    """Compact catalogue tile used by the farm-inputs / produce showcase.

    Title uses `<h3>` (not `<h4>`) so heading order stays sequential under
    the `<h2>` section header (WCAG `heading-order`).
    """
    image = picture(
        product_id,
        category=category,
        lang=lang,
        sizes="(max-width: 640px) 46vw, (max-width: 1024px) 30vw, 190px",
    )
    return f"""
    <article class="ag-showcase-card">
      <div class="ag-showcase-media">{image}</div>
      <div class="ag-showcase-body">
        <h3>{title}</h3>
        <span>{subtitle}</span>
      </div>
    </article>
    """


def insight_card(title: str, items, icon_name: str = "sparkles") -> str:
    rows = "".join(
        f'<li><span class="ag-li-icon">{icon(ci, 14)}</span><span>{text}</span></li>'
        for ci, text in items
    )
    return f"""
    <div class="ag-insight">
      <div class="ag-insight-head">{icon(icon_name, 18)}<span>{title}</span></div>
      <ul class="ag-insight-list">{rows}</ul>
    </div>
    """


def alert(tone: str, title: str, message: str, icon_name: Optional[str] = None) -> str:
    default_icons = {
        "success": "circle-check",
        "warning": "triangle-alert",
        "error": "triangle-alert",
        "info": "info",
    }
    icon_name = icon_name or default_icons.get(tone, "info")
    title_html = f"<b>{title}</b>" if title else ""
    return (
        f'<div class="ag-alert {tone}">'
        f'<span class="ag-alert-icon">{icon(icon_name, 18)}</span>'
        f"<div>{title_html}{message}</div></div>"
    )


def empty_state(icon_name: str, title: str, message: str) -> str:
    return f"""
    <div class="ag-empty">
      <div class="ag-empty-icon">{icon(icon_name, 28)}</div>
      <h3>{title}</h3>
      <p>{message}</p>
    </div>
    """


def status_badge(text: str, tone: str, icon_name: str) -> str:
    return f'<span class="ag-status {tone}">{icon(icon_name, 14)} {text}</span>'


def confidence_ring(percent: float, size: int = 96, stroke: int = 9) -> str:
    radius = (size - stroke) / 2
    circumference = 2 * math.pi * radius
    dash = circumference * max(0.0, min(100.0, percent)) / 100.0
    color = "#16a34a" if percent >= 75 else "#f59e0b" if percent >= 60 else "#dc2626"
    center = size / 2
    return f"""
    <div class="ag-conf-ring" style="width:{size}px;height:{size}px;">
      <svg width="{size}" height="{size}" viewBox="0 0 {size} {size}" aria-hidden="true">
        <circle cx="{center}" cy="{center}" r="{radius}" fill="none"
                stroke="#e6efe4" stroke-width="{stroke}"/>
        <circle cx="{center}" cy="{center}" r="{radius}" fill="none"
                stroke="{color}" stroke-width="{stroke}" stroke-linecap="round"
                stroke-dasharray="{dash:.2f} {circumference:.2f}"/>
      </svg>
      <span class="pct">{percent:.1f}%</span>
    </div>
    """


def diagnosis_card(result: dict, lang: str = "bn") -> str:
    is_healthy = result.get("status") == "Healthy"
    if is_healthy:
        badge = status_badge(t("card_healthy", lang), "healthy", "circle-check")
        remedy_tone = "success"
        remedy_title = t("card_healthy_remedy_title", lang)
        remedy_icon = "shield-check"
    else:
        badge = status_badge(t("card_infected", lang), "infected", "triangle-alert")
        remedy_tone = "warning"
        remedy_title = t("card_infected_remedy_title", lang)
        remedy_icon = "stethoscope"

    confidence_val = result.get("confidence", 0.0)
    if isinstance(confidence_val, str):
        try:
            confidence_val = float(confidence_val.replace("%", "").strip())
        except ValueError:
            confidence_val = 0.0

    conf_display = to_bangla_digits(f"{confidence_val:.1f}") if lang == "bn" else f"{confidence_val:.1f}"

    return f"""
    <div class="ag-result">
      <div class="ag-result-head">
        <div>
          <div class="ag-result-eyebrow">{t("card_diagnosis", lang)}</div>
          <h3 class="ag-result-title">{html.escape(result.get("name_bn" if lang == "bn" else "name", result["name"]))}</h3>
          {badge}
        </div>
        {confidence_ring(confidence_val)}
      </div>
      <div class="ag-result-grid">
        <div><span class="ag-k">{t("card_target_crop", lang)}</span><span class="ag-v">{html.escape(result.get("crop_bn" if lang == "bn" else "crop", result["crop"]))}</span></div>
        <div><span class="ag-k">{t("card_confidence", lang)}</span><span class="ag-v">{conf_display}%</span></div>
      </div>
      <div class="ag-result-block">
        <span class="ag-k">{t("card_symptoms", lang)}</span>
        <p>{html.escape(result.get("description_bn" if lang == "bn" else "description", result["description"]))}</p>
      </div>
      <div class="ag-alert {remedy_tone}">
        <span class="ag-alert-icon">{icon(remedy_icon, 18)}</span>
        <div><b>{remedy_title}</b>{html.escape(result.get("remedy_bn" if lang == "bn" else "remedy", result["remedy"]))}</div>
      </div>
    </div>
    """


def dealer_card(dealer: dict, lang: str = "bn", icon_name: str = "store") -> str:
    phone = html.escape(dealer.get("phone", ""))
    phone_clean = dealer.get("phone_clean", phone.replace(" ", "").replace("-", ""))
    name = dealer.get("name_en" if lang == "en" else "name", dealer["name"])
    addr = dealer.get("address_en" if lang == "en" else "address", dealer["address"])
    prods = dealer.get("products_en" if lang == "en" else "products", dealer["products"])
    verified_text = t("dealer_badge_verified", lang)
    call_label = t("dealer_call_btn", lang)

    return f"""
    <article class="ag-dealer">
      <div>
        <div class="ag-dealer-top">
          <div class="ag-dealer-logo">{icon(icon_name, 20)}</div>
          <span class="ag-verified">{icon("shield-check", 12)} {verified_text}</span>
        </div>
        <h3 class="ag-dealer-name">{html.escape(name)}</h3>
        <div class="ag-dealer-row">{icon("map-pin", 15)}<span>{html.escape(addr)}</span></div>
        <div class="ag-dealer-row">{icon("package", 15)}<span>{html.escape(prods)}</span></div>
      </div>
      <div class="ag-dealer-row" style="margin-top: 10px; padding-top: 8px; border-top: 1px solid var(--ag-border);">
        {icon("phone", 15)}
        <a href="tel:{phone_clean}" style="font-weight: 700; color: var(--ag-primary);">
          {call_label}: {phone}
        </a>
      </div>
    </article>
    """


# ==========================================
# SIRI-INSPIRED VOICE AI ASSISTANT HERO
# ==========================================
def ai_orb_hero(state: str = "idle", lang: str = "bn") -> str:
    """Renders the fluid 3D glowing AI orb, waveform bars, and status text."""
    status_title_key = f"ai_status_{state}"
    status_title = t(status_title_key, lang)
    status_sub = t("ai_status_idle_sub", lang)

    active_wave = "active" if state in ("listening", "processing", "speaking") else ""

    return f"""
    <div class="ag-ai-center-card">
      <div class="ag-ai-orb-wrap" data-state="{state}">
        <div class="ag-ai-orb"></div>
        <div class="ag-ai-ring-1"></div>
        <div class="ag-ai-ring-2"></div>
      </div>

      <div class="ag-wave-bars {active_wave}">
        <span class="ag-wave-bar"></span>
        <span class="ag-wave-bar"></span>
        <span class="ag-wave-bar"></span>
        <span class="ag-wave-bar"></span>
        <span class="ag-wave-bar"></span>
        <span class="ag-wave-bar"></span>
        <span class="ag-wave-bar"></span>
      </div>

      <h3 class="ag-ai-status-text">{status_title}</h3>
      <p class="ag-ai-status-sub">{status_sub}</p>
    </div>
    """


def compact_html(markup: str) -> str:
    """Collapse indentation so Streamlit's markdown parser treats it as HTML."""
    return " ".join(line.strip() for line in markup.splitlines() if line.strip())
