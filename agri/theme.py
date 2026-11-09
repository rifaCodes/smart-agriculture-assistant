"""Design system: global CSS + reusable HTML components with localization support."""

import html
import math

from .icons import icon
from .i18n import t


THEME_CSS = """
@import url('https://fonts.googleapis.com/css2?family=Hind+Siliguri:wght@400;500;600;700&family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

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
  font-family:'Hind Siliguri', 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif;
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
.ag-brand-name{font-weight:800;font-size:1.15rem;letter-spacing:.2px;color:#fff;line-height:1.2;}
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
  background:linear-gradient(135deg,#0d4529 0%,#145a37 60%,#1b6f44 100%);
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
  width:260px;height:260px;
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
.ag-stat:hover{transform:translateY(-3px);box-shadow:var(--ag-shadow-md);}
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

/* ---------- market card ---------- */
.ag-market{
  background:var(--ag-surface);
  border:1px solid var(--ag-border);
  border-radius:var(--ag-radius);
  padding:1.15rem;
  box-shadow:var(--ag-shadow-sm);
  transition:transform .18s ease, box-shadow .18s ease;
}
.ag-market:hover{transform:translateY(-3px);box-shadow:var(--ag-shadow-md);}
.ag-market-head{display:flex;align-items:center;justify-content:space-between;margin-bottom:.4rem;}
.ag-market-name{font-weight:700;font-size:.95rem;color:var(--ag-text);display:flex;align-items:center;gap:.4rem;}
.ag-market-price{font-size:1.45rem;font-weight:800;color:var(--ag-text);letter-spacing:-.01em;}
.ag-market-price span{font-size:.75rem;font-weight:600;color:var(--ag-muted);}
.ag-spark{margin-top:.6rem;width:100%;height:34px;display:block;}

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
}
.ag-dealer:hover{transform:translateY(-5px);box-shadow:var(--ag-shadow-md);border-color:#bfe0c2;}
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

    return f"""
    <div class="ag-result">
      <div class="ag-result-head">
        <div>
          <div class="ag-result-eyebrow">{t("card_diagnosis", lang)}</div>
          <h3 class="ag-result-title">{html.escape(result["name"])}</h3>
          {badge}
        </div>
        {confidence_ring(result["confidence"])}
      </div>
      <div class="ag-result-grid">
        <div><span class="ag-k">{t("card_target_crop", lang)}</span><span class="ag-v">{html.escape(result["crop"])}</span></div>
        <div><span class="ag-k">{t("card_confidence", lang)}</span><span class="ag-v">{result["confidence"]}%</span></div>
      </div>
      <div class="ag-result-block">
        <span class="ag-k">{t("card_symptoms", lang)}</span>
        <p>{html.escape(result["description"])}</p>
      </div>
      <div class="ag-alert {remedy_tone}">
        <span class="ag-alert-icon">{icon(remedy_icon, 18)}</span>
        <div><b>{remedy_title}</b>{html.escape(result["remedy"])}</div>
      </div>
    </div>
    """


def dealer_card(dealer: dict, lang: str = "bn", icon_name: str = "store") -> str:
    phone = html.escape(dealer["phone"])
    name = dealer.get("name_en" if lang == "en" else "name", dealer["name"])
    addr = dealer.get("address_en" if lang == "en" else "address", dealer["address"])
    prods = dealer.get("products_en" if lang == "en" else "products", dealer["products"])
    verified_text = t("dealer_badge_verified", lang)

    return f"""
    <article class="ag-dealer">
      <div class="ag-dealer-top">
        <div class="ag-dealer-logo">{icon(icon_name, 20)}</div>
        <span class="ag-verified">{icon("shield-check", 12)} {verified_text}</span>
      </div>
      <h3 class="ag-dealer-name">{html.escape(name)}</h3>
      <div class="ag-dealer-row">{icon("map-pin", 15)}<span>{html.escape(addr)}</span></div>
      <div class="ag-dealer-row">{icon("phone", 15)}<a href="tel:{phone}">{phone}</a></div>
      <div class="ag-dealer-row">{icon("package", 15)}<span>{html.escape(prods)}</span></div>
    </article>
    """


def compact_html(markup: str) -> str:
    """Collapse indentation so Streamlit's markdown parser treats it as HTML."""
    return " ".join(line.strip() for line in markup.splitlines() if line.strip())
