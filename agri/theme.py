"""Design system: global CSS + reusable HTML components.

All visuals live here so every page shares the same tokens, spacing, cards,
badges, alerts and animations. No business logic is defined in this module.
"""

import html
import math

from .icons import icon


THEME_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root{
  --ag-bg:#f5f8f4;
  --ag-surface:#ffffff;
  --ag-surface-2:#eef5ec;
  --ag-text:#0b1f16;
  --ag-muted:#5b6b62;
  --ag-border:#e2ece0;
  --ag-primary:#15803d;
  --ag-primary-2:#16a34a;
  --ag-primary-soft:#dcfce7;
  --ag-accent:#f59e0b;
  --ag-danger:#dc2626;
  --ag-radius:18px;
  --ag-shadow-sm:0 1px 2px rgba(11,31,22,.06);
  --ag-shadow-md:0 10px 30px rgba(11,31,22,.08);
  --ag-shadow-lg:0 24px 60px rgba(11,31,22,.16);
}

html, body, .stApp, [data-testid="stAppViewContainer"]{
  font-family:'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
  color:var(--ag-text);
}
.stApp{
  background:
    radial-gradient(1100px 520px at 105% -5%, rgba(34,197,94,.12), transparent 60%),
    radial-gradient(900px 480px at -10% 8%, rgba(132,204,22,.12), transparent 55%),
    var(--ag-bg);
}
[data-testid="stHeader"]{background:transparent;}
[data-testid="stToolbar"]{right:1rem;}
#MainMenu, footer{visibility:hidden;}
[data-testid="stAppDeployButton"]{display:none !important;}
.block-container{
  padding-top:1.5rem;
  padding-bottom:3.5rem;
  max-width:1180px;
  animation:agFadeUp .4s ease both;
}
[data-testid="stVerticalBlock"]{gap:.9rem;}
[data-testid="stHorizontalBlock"]{gap:1rem;}
[data-testid="stCaptionContainer"]{color:var(--ag-muted) !important;}

/* ---------- animations ---------- */
@keyframes agFadeUp{from{opacity:0;transform:translateY(10px);}to{opacity:1;transform:none;}}
@keyframes agFloat{0%,100%{transform:translateY(0);}50%{transform:translateY(-6px);}}
@keyframes agGradient{0%{background-position:0% 50%;}50%{background-position:100% 50%;}100%{background-position:0% 50%;}}
@keyframes agPulse{0%,100%{opacity:.6;transform:scale(.95);}50%{opacity:1;transform:scale(1.05);}}
@keyframes agSpin{to{transform:rotate(360deg);}}
@media (prefers-reduced-motion: reduce){
  *,*::before,*::after{
    animation-duration:.001ms !important;
    animation-iteration-count:1 !important;
    transition-duration:.001ms !important;
    scroll-behavior:auto !important;
  }
}

/* ---------- accessibility ---------- */
a:focus-visible, button:focus-visible, input:focus-visible, textarea:focus-visible, [tabindex]:focus-visible{
  outline:3px solid rgba(22,163,74,.45) !important;
  outline-offset:2px !important;
}

/* ---------- sidebar ---------- */
[data-testid="stSidebar"]{
  background:linear-gradient(180deg,#062b1c 0%,#0a3a26 45%,#0e4a30 100%);
  border-right:1px solid rgba(255,255,255,.08);
}
[data-testid="stSidebar"] [data-testid="stSidebarContent"]{padding-top:.6rem;}
[data-testid="stSidebar"] .block-container{padding-top:1rem;max-width:100%;}
[data-testid="stSidebar"] *{color:#e9f6ee;}
[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p{color:#b9dcc7;}

.ag-brand{display:flex;align-items:center;gap:.7rem;padding:.3rem .25rem 1.1rem;}
.ag-logo{
  width:46px;height:46px;border-radius:14px;display:grid;place-items:center;flex:0 0 auto;
  color:#052e16;background:linear-gradient(135deg,#4ade80,#22c55e);
  box-shadow:0 10px 24px rgba(34,197,94,.38);
}
.ag-brand-name{font-weight:800;font-size:1.05rem;letter-spacing:.2px;color:#fff;line-height:1.2;}
.ag-brand-sub{font-size:.72rem;color:#a7d7b9;letter-spacing:.02em;}

[data-testid="stSidebar"] .stButton > button,
[data-testid="stSidebar"] [data-testid="stBaseButton-secondary"],
[data-testid="stSidebar"] [data-testid="stBaseButton-primary"]{
  width:100%;
  justify-content:flex-start;
  gap:.6rem;
  border-radius:12px;
  padding:.6rem .78rem;
  font-weight:600;
  font-size:.9rem;
  transition:transform .16s ease, background .2s ease, border-color .2s ease, box-shadow .2s ease;
}
[data-testid="stSidebar"] [data-testid="stBaseButton-secondary"]{
  background:rgba(255,255,255,.055);
  color:#dcefe3;
  border:1px solid rgba(255,255,255,.10);
}
[data-testid="stSidebar"] [data-testid="stBaseButton-secondary"]:hover{
  background:rgba(255,255,255,.13);
  transform:translateX(4px);
  border-color:rgba(255,255,255,.28);
  color:#fff;
}
[data-testid="stSidebar"] [data-testid="stBaseButton-primary"]{
  background:linear-gradient(135deg,#34d399,#16a34a);
  color:#04240f;
  border:1px solid transparent;
  box-shadow:0 10px 24px rgba(22,163,74,.38);
}
[data-testid="stSidebar"] [data-testid="stBaseButton-primary"]:hover{
  transform:translateX(4px);
  box-shadow:0 14px 30px rgba(22,163,74,.5);
}

.ag-tip{
  display:flex;gap:.65rem;align-items:flex-start;
  background:rgba(255,255,255,.07);
  border:1px solid rgba(255,255,255,.12);
  border-radius:14px;padding:.8rem .85rem;margin-top:1.1rem;
}
.ag-tip-icon{
  width:32px;height:32px;border-radius:10px;display:grid;place-items:center;flex:0 0 auto;
  background:rgba(250,204,21,.16);color:#fde68a;
}
.ag-tip b{display:block;font-size:.8rem;color:#fff;margin-bottom:.15rem;}
.ag-tip p{margin:0;font-size:.74rem;line-height:1.45;color:#b9dcc7;}
.ag-side-foot{
  display:flex;align-items:center;gap:.45rem;margin-top:1rem;
  font-size:.72rem;color:#8fc3a4;
}

/* ---------- hero ---------- */
.ag-hero{
  position:relative;overflow:hidden;border-radius:26px;
  padding:2.1rem 2.2rem;
  background:linear-gradient(120deg,#064e3b 0%,#0f7a3d 45%,#4d7c0f 100%);
  background-size:180% 180%;
  animation:agGradient 16s ease infinite;
  color:#fff;box-shadow:var(--ag-shadow-lg);margin-bottom:1.6rem;
}
.ag-hero::before{
  content:"";position:absolute;right:-90px;bottom:-130px;width:360px;height:360px;border-radius:50%;
  background:radial-gradient(circle,rgba(255,255,255,.20),transparent 65%);
}
.ag-hero::after{
  content:"";position:absolute;left:-60px;top:-70px;width:230px;height:230px;border-radius:50%;
  background:radial-gradient(circle,rgba(163,230,53,.24),transparent 65%);
}
.ag-hero > *{position:relative;z-index:1;}
.ag-hero-badge{
  display:inline-flex;align-items:center;gap:.42rem;
  font-size:.7rem;font-weight:700;text-transform:uppercase;letter-spacing:.09em;
  background:rgba(255,255,255,.14);border:1px solid rgba(255,255,255,.24);
  padding:.36rem .72rem;border-radius:999px;backdrop-filter:blur(6px);color:#f0fff5;
}
.ag-hero h1{
  font-size:clamp(1.6rem,3.2vw,2.55rem);line-height:1.08;margin:.95rem 0 .55rem;
  font-weight:800;letter-spacing:-.025em;color:#fff;
}
.ag-hero p{max-width:62ch;color:#d7f3e1;font-size:1rem;line-height:1.55;margin:0;}
.ag-hero-chips{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1.15rem;}
.ag-chip{
  display:inline-flex;align-items:center;gap:.38rem;
  background:rgba(255,255,255,.12);border:1px solid rgba(255,255,255,.18);
  color:#eafff1;font-size:.76rem;font-weight:600;padding:.4rem .72rem;border-radius:999px;
}

/* ---------- grids ---------- */
.ag-grid{display:grid;gap:1rem;}
.ag-grid-4{grid-template-columns:repeat(4,minmax(0,1fr));}
.ag-grid-3{grid-template-columns:repeat(3,minmax(0,1fr));}
.ag-grid-2{grid-template-columns:repeat(2,minmax(0,1fr));}
@media (max-width:1100px){
  .ag-grid-4{grid-template-columns:repeat(2,minmax(0,1fr));}
  .ag-grid-3{grid-template-columns:repeat(2,minmax(0,1fr));}
}
@media (max-width:720px){
  .ag-grid-4,.ag-grid-3,.ag-grid-2{grid-template-columns:1fr;}
}

/* ---------- stat cards ---------- */
.ag-stat{
  background:var(--ag-surface);border:1px solid var(--ag-border);border-radius:var(--ag-radius);
  padding:1.05rem 1.15rem;box-shadow:var(--ag-shadow-sm);
  transition:transform .18s ease, box-shadow .18s ease, border-color .18s ease;
  position:relative;overflow:hidden;
}
.ag-stat::after{
  content:"";position:absolute;right:-30px;top:-30px;width:90px;height:90px;border-radius:50%;
  background:radial-gradient(circle,rgba(34,197,94,.10),transparent 70%);
}
.ag-stat:hover{transform:translateY(-4px);box-shadow:var(--ag-shadow-md);border-color:#cfe3cb;}
.ag-stat-top{display:flex;align-items:center;justify-content:space-between;gap:.5rem;}
.ag-stat-label{
  font-size:.72rem;font-weight:700;color:var(--ag-muted);
  text-transform:uppercase;letter-spacing:.06em;
}
.ag-stat-icon{width:38px;height:38px;border-radius:11px;display:grid;place-items:center;flex:0 0 auto;}
.ag-stat-value{font-size:1.6rem;font-weight:800;letter-spacing:-.02em;margin:.5rem 0 .4rem;color:var(--ag-text);}
.ag-stat-hint{font-size:.74rem;color:var(--ag-muted);margin-top:.35rem;}
.ag-delta{
  display:inline-flex;align-items:center;gap:.28rem;font-size:.73rem;font-weight:700;
  padding:.24rem .52rem;border-radius:999px;line-height:1;
}
.ag-delta.up{color:#15803d;background:#dcfce7;}
.ag-delta.down{color:#b91c1c;background:#fee2e2;}
.ag-delta.neutral{color:#475569;background:#eef2f6;}
.tone-green{background:#dcfce7;color:#15803d;}
.tone-blue{background:#e0f2fe;color:#0284c7;}
.tone-amber{background:#fef3c7;color:#b45309;}
.tone-violet{background:#ede9fe;color:#7c3aed;}
.tone-rose{background:#ffe4e6;color:#be123c;}

/* ---------- section headers ---------- */
.ag-section{display:flex;align-items:flex-start;gap:.8rem;margin:1.9rem 0 1rem;}
.ag-section-icon{
  width:40px;height:40px;border-radius:12px;display:grid;place-items:center;flex:0 0 auto;
  background:var(--ag-primary-soft);color:var(--ag-primary);
}
.ag-section h2{font-size:1.14rem;font-weight:800;margin:0;letter-spacing:-.01em;color:var(--ag-text);}
.ag-section p{margin:.16rem 0 0;color:var(--ag-muted);font-size:.84rem;line-height:1.45;}

/* ---------- market cards ---------- */
.ag-market{
  background:var(--ag-surface);border:1px solid var(--ag-border);border-radius:var(--ag-radius);
  padding:1.05rem 1.1rem;box-shadow:var(--ag-shadow-sm);
  display:flex;flex-direction:column;gap:.4rem;
  transition:transform .18s ease, box-shadow .18s ease, border-color .18s ease;
}
.ag-market:hover{transform:translateY(-4px);box-shadow:var(--ag-shadow-md);border-color:#cfe3cb;}
.ag-market-head{display:flex;align-items:center;justify-content:space-between;gap:.4rem;}
.ag-market-name{
  display:inline-flex;align-items:center;gap:.4rem;font-weight:700;font-size:.86rem;
  color:var(--ag-text);
}
.ag-market-name svg{color:var(--ag-primary);}
.ag-market-price{font-size:1.32rem;font-weight:800;letter-spacing:-.02em;color:var(--ag-text);}
.ag-market-price span{font-size:.72rem;font-weight:600;color:var(--ag-muted);}
.ag-spark{display:block;margin-top:.25rem;}

/* ---------- insight card ---------- */
.ag-insight{
  background:linear-gradient(160deg,#ffffff,#f3faf2);
  border:1px solid var(--ag-border);border-radius:var(--ag-radius);
  padding:1.1rem 1.15rem;box-shadow:var(--ag-shadow-sm);height:100%;
}
.ag-insight-head{
  display:flex;align-items:center;gap:.5rem;font-weight:800;font-size:.95rem;
  color:var(--ag-text);margin-bottom:.7rem;
}
.ag-insight-head svg{color:var(--ag-primary);}
.ag-insight-list{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:.65rem;}
.ag-insight-list li{display:flex;gap:.55rem;align-items:flex-start;font-size:.84rem;line-height:1.45;color:var(--ag-muted);}
.ag-li-icon{
  width:26px;height:26px;border-radius:8px;display:grid;place-items:center;flex:0 0 auto;
  background:var(--ag-primary-soft);color:var(--ag-primary);
}

/* ---------- inputs / widget cards ---------- */
.st-key-advice_type_card,
.st-key-advice_voice_card{
  background:var(--ag-surface);
  border:1px solid var(--ag-border) !important;
  border-radius:var(--ag-radius) !important;
  box-shadow:var(--ag-shadow-sm);
  padding:.9rem !important;
  transition:box-shadow .2s ease, border-color .2s ease;
}
.st-key-advice_type_card:hover,
.st-key-advice_voice_card:hover{border-color:#cfe3cb !important;box-shadow:var(--ag-shadow-md);}

.ag-input-head{
  display:flex;align-items:center;gap:.5rem;font-weight:700;font-size:.9rem;
  color:var(--ag-text);margin:.2rem 0 .55rem;
}
.ag-input-head svg{color:var(--ag-primary);}
.ag-suggest-label{
  font-size:.74rem;font-weight:700;text-transform:uppercase;letter-spacing:.06em;
  color:var(--ag-muted);margin:1rem 0 .5rem;
}

[data-testid="stTextInputRootElement"]{
  border:1px solid var(--ag-border) !important;
  border-radius:12px !important;
  background:#fff !important;
  transition:border-color .18s ease, box-shadow .18s ease;
}
[data-testid="stTextInputRootElement"]:focus-within{
  border-color:#16a34a !important;
  box-shadow:0 0 0 3px rgba(22,163,74,.15) !important;
}
[data-testid="stTextInputField"]{
  border:0 !important;box-shadow:none !important;
  padding:.62rem .85rem !important;font-size:.92rem !important;
  background:transparent !important;color:var(--ag-text) !important;
  outline:none !important;
}
[data-testid="stTextInputField"]::placeholder{color:#93a39a !important;}

/* ---------- buttons ---------- */
[data-testid="stMainBlockContainer"] [data-testid="stBaseButton-primary"],
[data-testid="stMainBlockContainer"] .stButton > button[kind="primary"]{
  background:linear-gradient(135deg,#22c55e,#15803d);
  color:#fff;
  border:0;
  border-radius:12px;
  padding:.6rem 1.15rem;
  font-weight:700;
  box-shadow:0 8px 20px rgba(22,163,74,.28);
  transition:transform .15s ease, box-shadow .2s ease, filter .2s ease;
}
[data-testid="stMainBlockContainer"] [data-testid="stBaseButton-primary"]:hover,
[data-testid="stMainBlockContainer"] .stButton > button[kind="primary"]:hover{
  transform:translateY(-2px);
  box-shadow:0 12px 26px rgba(22,163,74,.38);
  filter:brightness(1.04);
}
[data-testid="stMainBlockContainer"] [data-testid="stBaseButton-primary"]:active{
  transform:translateY(0) scale(.99);
}
[data-testid="stMainBlockContainer"] [data-testid="stBaseButton-secondary"]{
  background:#f4faf3;
  color:#166534;
  border:1px solid #d6e9d2;
  border-radius:11px;
  font-weight:600;
  transition:transform .15s ease, background .18s ease, border-color .18s ease;
}
[data-testid="stMainBlockContainer"] [data-testid="stBaseButton-secondary"]:hover{
  background:#e9f7e6;
  border-color:#b7ddb1;
  transform:translateY(-1px);
}

/* ---------- answers / alerts ---------- */
.ag-answer{
  display:flex;gap:.85rem;align-items:flex-start;
  background:linear-gradient(160deg,#f0fdf4,#ffffff);
  border:1px solid #bbf7d0;border-radius:var(--ag-radius);
  padding:1.15rem 1.2rem;box-shadow:var(--ag-shadow-sm);
  color:#14532d;font-size:.95rem;line-height:1.6;
}
.ag-answer-icon{
  width:40px;height:40px;border-radius:12px;display:grid;place-items:center;flex:0 0 auto;
  background:#dcfce7;color:#15803d;
}
.ag-answer p{margin:0 0 .55rem;color:#14532d;}
.ag-answer p:last-child{margin-bottom:0;}
.ag-audio-label{
  display:flex;align-items:center;gap:.45rem;font-size:.8rem;font-weight:700;
  color:var(--ag-muted);margin:.9rem 0 .35rem;
}
.ag-audio-label svg{color:var(--ag-primary);}
audio{width:100%;height:44px;border-radius:12px;}

.ag-alert{
  display:flex;gap:.7rem;padding:.9rem 1rem;border-radius:14px;border:1px solid;
  font-size:.88rem;line-height:1.5;margin:.45rem 0;
}
.ag-alert-icon{flex:0 0 auto;margin-top:.05rem;}
.ag-alert b{display:block;margin-bottom:.12rem;}
.ag-alert.success{background:#f0fdf4;border-color:#bbf7d0;color:#166534;}
.ag-alert.warning{background:#fffbeb;border-color:#fde68a;color:#92400e;}
.ag-alert.error{background:#fef2f2;border-color:#fecaca;color:#991b1b;}
.ag-alert.info{background:#eff6ff;border-color:#bfdbfe;color:#1e40af;}

/* ---------- empty states ---------- */
.ag-empty{
  text-align:center;padding:2.6rem 1.5rem;
  border:1.5px dashed #cfe3cb;border-radius:22px;
  background:linear-gradient(180deg,#ffffff,#f4faf3);color:var(--ag-muted);
}
.ag-empty-icon{
  width:64px;height:64px;border-radius:20px;display:grid;place-items:center;
  margin:0 auto .9rem;background:var(--ag-primary-soft);color:var(--ag-primary);
  animation:agFloat 3.5s ease-in-out infinite;
}
.ag-empty h3{margin:0 0 .35rem;color:var(--ag-text);font-size:1.05rem;font-weight:800;}
.ag-empty p{margin:0 auto;max-width:48ch;font-size:.88rem;line-height:1.5;}

/* ---------- diagnosis ---------- */
.ag-result{
  background:var(--ag-surface);border:1px solid var(--ag-border);border-radius:var(--ag-radius);
  padding:1.2rem;box-shadow:var(--ag-shadow-sm);
}
.ag-result-head{display:flex;align-items:center;justify-content:space-between;gap:1rem;}
.ag-result-eyebrow{
  font-size:.7rem;font-weight:700;text-transform:uppercase;letter-spacing:.09em;
  color:var(--ag-muted);margin-bottom:.2rem;
}
.ag-result-title{font-size:1.15rem;font-weight:800;margin:0 0 .5rem;color:var(--ag-text);line-height:1.25;}
.ag-status{
  display:inline-flex;align-items:center;gap:.4rem;font-weight:700;font-size:.76rem;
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
  display:block;font-size:.7rem;font-weight:700;text-transform:uppercase;
  letter-spacing:.06em;color:var(--ag-muted);margin-bottom:.2rem;
}
.ag-v{font-size:.9rem;font-weight:700;color:var(--ag-text);}
.ag-result-block{margin:.7rem 0;}
.ag-result-block p{margin:0;font-size:.86rem;line-height:1.55;color:var(--ag-muted);}

/* ---------- dealer cards ---------- */
.ag-dealer{
  background:var(--ag-surface);border:1px solid var(--ag-border);border-radius:var(--ag-radius);
  padding:1.15rem;box-shadow:var(--ag-shadow-sm);height:100%;
  transition:transform .18s ease, box-shadow .18s ease, border-color .18s ease;
}
.ag-dealer:hover{transform:translateY(-5px);box-shadow:var(--ag-shadow-md);border-color:#bfe0c2;}
.ag-dealer-top{display:flex;align-items:center;justify-content:space-between;margin-bottom:.7rem;}
.ag-dealer-logo{
  width:42px;height:42px;border-radius:12px;display:grid;place-items:center;
  background:var(--ag-primary-soft);color:var(--ag-primary);
}
.ag-verified{
  display:inline-flex;align-items:center;gap:.28rem;font-size:.68rem;font-weight:700;
  color:#15803d;background:#dcfce7;padding:.28rem .55rem;border-radius:999px;
}
.ag-dealer-name{font-weight:800;font-size:1rem;margin:0 0 .6rem;color:var(--ag-text);line-height:1.3;}
.ag-dealer-row{
  display:flex;align-items:flex-start;gap:.5rem;font-size:.84rem;color:var(--ag-muted);
  margin:.42rem 0;line-height:1.45;
}
.ag-dealer-row svg{flex:0 0 auto;margin-top:.08rem;color:#16a34a;}
.ag-dealer a{color:var(--ag-primary);font-weight:600;text-decoration:none;}
.ag-dealer a:hover{text-decoration:underline;}

.ag-result-count{
  display:inline-flex;align-items:center;gap:.42rem;font-size:.8rem;font-weight:700;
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

/* ---------- responsive ---------- */
@media (max-width:720px){
  .ag-hero{padding:1.5rem 1.25rem;border-radius:20px;}
  .ag-hero p{font-size:.92rem;}
  .ag-section{margin:1.5rem 0 .8rem;}
  .ag-result-grid{grid-template-columns:1fr;}
  .ag-result-head{flex-direction:column;align-items:flex-start;}
  .ag-stat-value{font-size:1.45rem;}
}
"""


# ==========================================
# COMPONENT BUILDERS
# ==========================================
def brand() -> str:
    return f"""
    <div class="ag-brand">
      <div class="ag-logo">{icon("leaf", 26)}</div>
      <div>
        <div class="ag-brand-name">AgroAssistant</div>
        <div class="ag-brand-sub">Smart farming, simplified</div>
      </div>
    </div>
    """


def sidebar_tip() -> str:
    return f"""
    <div class="ag-tip">
      <div class="ag-tip-icon">{icon("lightbulb", 17)}</div>
      <div>
        <b>Quick tip</b>
        <p>Upload well-lit, close-up leaf photos for the most useful diagnosis.</p>
      </div>
    </div>
    """


def sidebar_footer() -> str:
    return (
        '<div class="ag-side-foot">'
        + icon("shield-check", 14)
        + "<span>Verified by extension officers</span></div>"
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
    if not values:
        return ""
    lo, hi = min(values), max(values)
    span = (hi - lo) or 1
    step = width / max(1, len(values) - 1)
    points = " ".join(
        f"{i * step:.1f},{height - 4 - (value - lo) / span * (height - 8):.1f}"
        for i, value in enumerate(values)
    )
    return (
        f'<svg class="ag-spark" width="{width}" height="{height}" '
        f'viewBox="0 0 {width} {height}" aria-hidden="true">'
        f'<polyline points="{points}" fill="none" stroke="{color}" '
        'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
    )


def market_card(
    icon_name: str,
    name: str,
    price: str,
    unit: str,
    delta: str,
    tone: str = "up",
    values=None,
) -> str:
    color = "#16a34a" if tone == "up" else "#dc2626" if tone == "down" else "#64748b"
    arrow = (
        icon("trending-up", 12)
        if tone == "up"
        else icon("trending-down", 12)
        if tone == "down"
        else ""
    )
    return f"""
    <div class="ag-market">
      <div class="ag-market-head">
        <span class="ag-market-name">{icon(icon_name, 16)} {name}</span>
        <span class="ag-delta {tone}">{arrow}{delta}</span>
      </div>
      <div class="ag-market-price">{price} <span>/ {unit}</span></div>
      {sparkline(values or [], color)}
    </div>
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


def alert(tone: str, title: str, message: str, icon_name: str | None = None) -> str:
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


def diagnosis_card(result: dict) -> str:
    if result["status"] == "Healthy":
        badge = status_badge("Healthy", "healthy", "circle-check")
        remedy_tone = "success"
        remedy_title = "Keep it up"
        remedy_icon = "shield-check"
    else:
        badge = status_badge("Infection detected", "infected", "triangle-alert")
        remedy_tone = "warning"
        remedy_title = "Recommended treatment"
        remedy_icon = "stethoscope"

    return f"""
    <div class="ag-result">
      <div class="ag-result-head">
        <div>
          <div class="ag-result-eyebrow">Diagnosis</div>
          <h3 class="ag-result-title">{html.escape(result["name"])}</h3>
          {badge}
        </div>
        {confidence_ring(result["confidence"])}
      </div>
      <div class="ag-result-grid">
        <div><span class="ag-k">Target crop</span><span class="ag-v">{html.escape(result["crop"])}</span></div>
        <div><span class="ag-k">Confidence</span><span class="ag-v">{result["confidence"]}%</span></div>
      </div>
      <div class="ag-result-block">
        <span class="ag-k">Symptoms</span>
        <p>{html.escape(result["description"])}</p>
      </div>
      <div class="ag-alert {remedy_tone}">
        <span class="ag-alert-icon">{icon(remedy_icon, 18)}</span>
        <div><b>{remedy_title}</b>{html.escape(result["remedy"])}</div>
      </div>
    </div>
    """


def dealer_card(dealer: dict, icon_name: str = "store") -> str:
    phone = html.escape(dealer["phone"])
    return f"""
    <article class="ag-dealer">
      <div class="ag-dealer-top">
        <div class="ag-dealer-logo">{icon(icon_name, 20)}</div>
        <span class="ag-verified">{icon("shield-check", 12)} Verified</span>
      </div>
      <h3 class="ag-dealer-name">{html.escape(dealer["name"])}</h3>
      <div class="ag-dealer-row">{icon("map-pin", 15)}<span>{html.escape(dealer["address"])}</span></div>
      <div class="ag-dealer-row">{icon("phone", 15)}<a href="tel:{phone}">{phone}</a></div>
      <div class="ag-dealer-row">{icon("package", 15)}<span>{html.escape(dealer["products"])}</span></div>
    </article>
    """


def compact_html(markup: str) -> str:
    """Collapse indentation so Streamlit's markdown parser treats it as HTML.

    Markdown treats four-space indented lines as code blocks, which broke
    multi-line card markup. Joining trimmed lines with single spaces keeps the
    DOM intact (whitespace between tags is not significant).
    """
    return " ".join(line.strip() for line in markup.splitlines() if line.strip())
