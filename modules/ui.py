import inspect
import streamlit as st

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');
:root{--ink:#1f3a2f;--muted:#5f7a6d;--bg:#f3f9f5;--soft:#e3f3ea;--line:#d5e8dc;--green:#2e9d6a;--green2:#247f55;--sun:#ffe9a8;--peach:#ffe8dc;--bad:#d64545}
html,body,[class*="css"],.stApp,button,input,textarea{font-family:'Plus Jakarta Sans','Segoe UI',system-ui,sans-serif}
.stApp{background:var(--bg);color:var(--ink)}
.block-container{padding-top:1.6rem;padding-bottom:3rem;max-width:1180px}
[data-testid="stHeader"]{background:transparent}
footer,#MainMenu{visibility:hidden}
[data-testid="stSidebarNav"],[data-testid="stSidebarNavItems"],[data-testid="stSidebarNavSeparator"]{display:none!important}
h1,h2,h3{color:var(--ink);font-weight:800;letter-spacing:-.01em}
[data-testid="stSidebar"]{background:var(--soft);border-right:1px solid var(--line)}
[data-testid="stSidebar"] *{color:var(--ink)}
.tw-brand{display:flex;align-items:center;gap:12px;margin:4px 0 6px}
.tw-brand-key{width:42px;height:42px;border-radius:12px;background:linear-gradient(#3fb67f,#2e9d6a);color:#fff!important;font-weight:800;font-size:1.3rem;display:flex;align-items:center;justify-content:center;box-shadow:0 4px 0 #1d6b46}
.tw-brand-name{font-size:1.35rem;font-weight:800;line-height:1.1}
.tw-brand-sub{font-size:.8rem;color:var(--muted)!important}
.tw-nav-title{font-size:.82rem;font-weight:700;color:var(--muted)!important;margin:18px 0 6px 4px}
.stButton,[data-testid="stButton"],[data-testid="stFormSubmitButton"]{width:100%}
.stButton>button,[data-testid="stButton"]>button,[data-testid="stFormSubmitButton"]>button,[data-testid="stDownloadButton"]>button{width:100%;border-radius:12px;font-weight:700;padding:.6rem 1rem;border:1.5px solid var(--green);background:#fff;color:var(--green2);transition:background .15s}
.stButton>button:hover,[data-testid="stButton"]>button:hover,[data-testid="stDownloadButton"]>button:hover{background:var(--soft);color:var(--green2);border-color:var(--green)}
.stButton>button[kind="primary"],[data-testid="stBaseButton-primary"],[data-testid="stFormSubmitButton"]>button{background:var(--green);border-color:var(--green);color:#fff}
.stButton>button[kind="primary"]:hover,[data-testid="stBaseButton-primary"]:hover,[data-testid="stFormSubmitButton"]>button:hover{background:var(--green2);border-color:var(--green2);color:#fff}
.stButton>button[kind="primary"] p,[data-testid="stBaseButton-primary"] p,[data-testid="stFormSubmitButton"]>button p{color:#fff}
.stButton>button:focus-visible{outline:3px solid #bfe6cf;outline-offset:2px}
[data-testid="stSidebar"] .stButton>button,[data-testid="stSidebar"] [data-testid="stButton"]>button{justify-content:flex-start;text-align:left;background:transparent;border:0;color:var(--ink);font-weight:600;padding:.62rem .9rem}
[data-testid="stSidebar"] .stButton>button p,[data-testid="stSidebar"] [data-testid="stButton"]>button p{text-align:left;color:inherit}
[data-testid="stSidebar"] .stButton>button:hover,[data-testid="stSidebar"] [data-testid="stButton"]>button:hover{background:rgba(46,157,106,.12)}
[data-testid="stSidebar"] .stButton>button[kind="primary"],[data-testid="stSidebar"] [data-testid="stBaseButton-primary"]{background:var(--green);color:#fff;box-shadow:0 6px 14px rgba(46,157,106,.28)}
[data-testid="stSidebar"] .stButton>button[kind="primary"] p,[data-testid="stSidebar"] [data-testid="stBaseButton-primary"] p{color:#fff!important}
.tw-user{background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px 14px;margin:14px 0 8px}
.tw-user b{display:block;font-size:.98rem}
.tw-user span{font-size:.8rem;color:var(--muted)!important}
[data-testid="stForm"],[data-testid="stVerticalBlockBorderWrapper"]{border-radius:20px}
[data-testid="stForm"]{background:#fff;border:1px solid var(--line);padding:1.6rem 1.6rem 1.1rem;box-shadow:0 12px 34px rgba(31,58,47,.07)}
[data-testid="stVerticalBlockBorderWrapper"]{background:#fff;border-color:var(--line)}
div[data-baseweb="input"],div[data-baseweb="base-input"],div[data-baseweb="select"]>div,div[data-baseweb="textarea"]{border-radius:12px!important}
[data-testid="stTextInput"] label p,[data-testid="stSelectbox"] label p,[data-testid="stTextArea"] label p{font-weight:600}
[data-testid="stDataFrame"]{border-radius:16px;overflow:hidden;border:1px solid var(--line)}
.tw-page-head{margin:0 0 1.3rem}
.tw-page-head h1{margin:0;font-size:2rem;padding:0}
.tw-page-head p{margin:.35rem 0 0;color:var(--muted);font-size:1.02rem}
.tw-section{font-size:1.2rem;font-weight:800;margin:1.7rem 0 .7rem}
.tw-panel-title{font-weight:800;font-size:1.05rem;margin-bottom:4px}
.tw-stat{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 18px;min-height:112px;margin-bottom:12px}
.tw-stat-top{display:flex;align-items:center;gap:8px;color:var(--muted);font-weight:600;font-size:.88rem}
.tw-stat-ico{width:30px;height:30px;border-radius:10px;background:var(--soft);display:flex;align-items:center;justify-content:center;font-size:1rem}
.tw-stat-val{font-size:2.05rem;font-weight:800;margin-top:8px;line-height:1.1;font-variant-numeric:tabular-nums}
.tw-stat-hint{font-size:.8rem;color:var(--muted);margin-top:2px}
.tw-stat.bad .tw-stat-val{color:var(--bad)}
.tw-stat.bad .tw-stat-ico{background:#fde7e7}
.tw-banner{background:linear-gradient(120deg,#d9f0e2,#eaf7ef 60%,#fff3cf);border:1px solid var(--line);border-radius:26px;padding:30px 34px;margin-bottom:1.1rem}
.tw-banner h1{margin:0;font-size:2.1rem}
.tw-banner p{margin:.5rem 0 0;color:var(--muted);font-size:1.05rem;max-width:620px}
.tw-banner .tw-pill{display:inline-block;margin-top:14px;background:#fff;border-radius:99px;padding:6px 14px;font-weight:700;font-size:.9rem;color:#a76a00;border:1px solid #f4dca0}
.tw-keys{display:flex;flex-direction:column;gap:12px;align-items:center}
.tw-row{display:flex;gap:12px}
.tw-row.off{margin-left:34px}
.tw-key{width:68px;height:68px;border-radius:16px;background:linear-gradient(#fff,#eef7f1);border:1px solid #cfe3d6;color:var(--ink);font-weight:800;font-size:1.6rem;display:flex;align-items:center;justify-content:center;box-shadow:0 7px 0 #bcd8c6,0 16px 22px rgba(31,58,47,.10)}
.tw-key.hot{background:linear-gradient(#3fb67f,#2e9d6a);border-color:#2e9d6a;color:#fff;box-shadow:0 7px 0 #1d6b46,0 16px 22px rgba(31,58,47,.14)}
.tw-key.space{width:320px;font-size:1.05rem;font-weight:700;color:var(--green2)}
.tw-nav{display:flex;align-items:center;justify-content:space-between;margin-bottom:18px;padding:4px 4px}
.tw-nav .tw-brand-name{font-size:1.4rem}
.tw-nav-tag{font-size:.9rem;font-weight:600;color:var(--muted)}
.tw-hero{background:linear-gradient(120deg,#dff2e6 0%,#eef8f2 55%,#fff3cf 120%);border:1px solid var(--line);border-radius:30px;padding:54px 50px 46px;display:flex;gap:30px;align-items:center;justify-content:space-between;flex-wrap:wrap}
.tw-hero-text{flex:1 1 380px;max-width:540px}
.tw-hero h1{font-size:3.2rem;line-height:1.08;margin:0 0 16px}
.tw-hero p{color:var(--muted);font-size:1.15rem;line-height:1.6;margin:0}
.tw-hero .tw-keys{flex:0 0 auto;padding:10px 6px 22px}
.tw-facts{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px;margin:20px 0 6px}
.tw-fact{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 18px}
.tw-fact b{display:block;font-size:1.35rem;color:var(--green2)}
.tw-fact span{color:var(--muted);font-size:.92rem}
.tw-h2{font-size:1.8rem;font-weight:800;margin:2.6rem 0 .4rem}
.tw-sub{color:var(--muted);margin:0 0 1.1rem;max-width:640px}
.tw-steps{display:grid;grid-template-columns:repeat(auto-fit,minmax(220px,1fr));gap:16px}
.tw-step{background:#fff;border:1px solid var(--line);border-radius:20px;padding:20px}
.tw-step .n{width:34px;height:34px;border-radius:50%;background:var(--green);color:#fff;font-weight:800;display:flex;align-items:center;justify-content:center;margin-bottom:12px}
.tw-step h3{margin:0 0 6px;font-size:1.08rem}
.tw-step p{margin:0;color:var(--muted);line-height:1.5}
.tw-features{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:16px}
.tw-feature{background:#fff;border:1px solid var(--line);border-radius:20px;padding:22px}
.tw-feature .ico{width:46px;height:46px;border-radius:14px;background:var(--soft);display:flex;align-items:center;justify-content:center;font-size:1.4rem;margin-bottom:12px}
.tw-feature.warm .ico{background:var(--sun)}
.tw-feature.rose .ico{background:#fde7e7}
.tw-feature h3{margin:0 0 6px;font-size:1.1rem}
.tw-feature p{margin:0;color:var(--muted);line-height:1.55}
.tw-portal h3{margin:0 0 4px;font-size:1.4rem}
.tw-portal p{margin:0 0 10px;color:var(--muted)}
.tw-portal ul{margin:0 0 12px;padding-left:1.1rem;color:var(--ink);line-height:1.8}
.tw-portal .badge{display:inline-block;border-radius:99px;padding:4px 12px;font-weight:700;font-size:.82rem;background:var(--soft);color:var(--green2);margin-bottom:10px}
.tw-portal.admin .badge{background:var(--peach);color:#b45309}
.tw-footer{text-align:center;color:var(--muted);margin:3rem 0 .5rem;font-size:.92rem}
.tw-auth-art{background:linear-gradient(160deg,#dff2e6,#eef8f2 70%);border:1px solid var(--line);border-radius:28px;padding:40px 34px 34px;min-height:560px;display:flex;flex-direction:column;justify-content:space-between}
.tw-auth-art.admin{background:linear-gradient(160deg,#ffe8dc,#fff6ee 70%)}
.tw-auth-art h2{font-size:2rem;line-height:1.2;margin:0 0 10px}
.tw-auth-art p{color:var(--muted);margin:0;line-height:1.55}
.tw-auth-art .tw-keys{margin:26px 0}
.tw-auth-art .tw-key{width:58px;height:58px;font-size:1.35rem;border-radius:14px}
.tw-auth-art .tw-key.space{width:276px;font-size:.95rem}
.tw-auth-art.admin .tw-key.hot{background:linear-gradient(#f59e5b,#e8803a);border-color:#e8803a;box-shadow:0 7px 0 #a8531c}
.tw-points{display:flex;flex-direction:column;gap:10px}
.tw-points div{font-weight:600;display:flex;gap:10px;align-items:center}
.tw-points i{font-style:normal;width:28px;height:28px;border-radius:9px;background:#fff;display:flex;align-items:center;justify-content:center;font-size:.9rem}
.tw-auth-title{margin:6px 0 4px;font-size:2rem;font-weight:800}
.tw-auth-sub{margin:0 0 18px;color:var(--muted)}
.tw-ach-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:14px}
.tw-ach{display:flex;gap:14px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px 18px}
.tw-ach .ico{width:52px;height:52px;border-radius:16px;background:#eef2ef;display:flex;align-items:center;justify-content:center;font-size:1.5rem;filter:grayscale(1);opacity:.6}
.tw-ach b{display:block;font-size:1.02rem}
.tw-ach span{color:var(--muted);font-size:.9rem}
.tw-ach.on{border-color:#bfe6cf;background:#f6fcf8}
.tw-ach.on .ico{background:var(--soft);filter:none;opacity:1}
.tw-result{background:#fff;border:1px solid #bfe6cf;border-radius:20px;padding:18px 22px;margin:18px 0 8px}
.tw-result h3{margin:0 0 2px}
.tw-result p{margin:0;color:var(--muted)}
.rv{background:#fff;border:1px solid var(--line);border-radius:18px;padding:20px 26px;font-size:1.15rem;line-height:2.3}
.rv-ok{color:var(--ink)}
.rv-w.err{text-decoration:underline wavy var(--bad);text-underline-offset:5px}
.rv-bad{color:var(--bad);font-weight:800;background:#fde7e7;border-radius:4px}
.rv-w.err.full{color:var(--bad);font-weight:700}
.rv-fix{font-size:.78rem;color:var(--green2);background:var(--soft);border-radius:6px;padding:0 6px;margin:0 4px 0 3px;font-weight:700}
.rv-extra{color:var(--bad);text-decoration:line-through;background:#fde7e7;border-radius:4px;padding:0 3px}
.rv-miss{color:#a76a00;background:#fff1cc;border-radius:6px;padding:0 5px;border:1px dashed #e8c66b}
.rv-typed{font-size:.78rem;color:var(--bad);background:#fde7e7;border-radius:6px;padding:0 6px;margin:0 4px 0 3px;font-weight:700}
.rv-skip{color:var(--bad);background:#fde7e7;border:1px dashed #e8a0a0;border-radius:6px;padding:0 4px;font-weight:700}
.rv-pending{color:#9bb0a4}
.tw-timer{display:inline-flex;align-items:center;gap:16px;background:var(--green);color:#fff;border-radius:18px;padding:10px 26px;box-shadow:0 10px 22px rgba(46,157,106,.28)}
.tw-timer.low{background:var(--bad);box-shadow:0 10px 22px rgba(214,69,69,.28)}
.tw-timer-digits{font-size:2.6rem;font-weight:800;letter-spacing:1px;font-variant-numeric:tabular-nums;line-height:1.1}
.tw-timer-label{font-size:.95rem;font-weight:600;opacity:.92}
[data-testid="stElementContainer"]:has(.tw-timer),[data-testid="element-container"]:has(.tw-timer){position:sticky;top:3.6rem;z-index:99;background:var(--bg);padding:8px 0}
.tw-colhead{margin:0 0 8px 4px;font-weight:700;color:var(--muted);font-size:.95rem}
.tw-ref{background:#fff;border:1px solid var(--line);border-radius:18px;padding:18px 22px;font-size:1.15rem;line-height:1.95;height:320px;overflow-y:auto;color:var(--ink)}
.tw-mtable-wrap{background:#fff;border:1px solid var(--line);border-radius:18px;max-height:420px;overflow:auto}
.tw-mtable{width:100%;border-collapse:collapse;font-size:1rem}
.tw-mtable th{position:sticky;top:0;background:var(--soft);text-align:left;padding:10px 16px;font-size:.85rem;color:var(--muted)}
.tw-mtable td{padding:10px 16px;border-top:1px solid var(--line);vertical-align:middle}
.tw-mtable .exp{color:var(--green2);font-weight:700}
.tw-mtable .typ{color:var(--bad);font-weight:700}
.tw-mtable .none{color:#9bb0a4}
.tw-tag{display:inline-block;border-radius:99px;padding:2px 12px;font-weight:700;font-size:.8rem}
.tw-tag.Incorrect{background:#fde7e7;color:var(--bad)}
.tw-tag.Missing{background:#fff1cc;color:#a76a00}
.tw-tag.Extra{background:#f3e3f1;color:#9b3d8f}
.tw-nomistake{background:#effaf3;border:1px solid #bfe6cf;border-radius:16px;padding:16px 20px;color:var(--green2);font-weight:700}
.tw-mcounts{display:flex;gap:10px;flex-wrap:wrap;margin:0 0 10px}
.rv-legend{display:flex;gap:18px;flex-wrap:wrap;margin:0 0 10px;color:var(--muted);font-size:.9rem}
@media (max-width:900px){.tw-hero{padding:30px 22px}.tw-hero h1{font-size:2.2rem}.tw-key{width:52px;height:52px;font-size:1.2rem}.tw-key.space{width:230px}.tw-auth-art{min-height:auto}}
"""

HIDE_SIDEBAR = """[data-testid="stSidebar"],[data-testid="collapsedControl"],[data-testid="stSidebarCollapsedControl"]{display:none!important}"""


def html(s):
    # Join lines without indentation so Markdown never treats the HTML as a code block.
    return "".join(line.strip() for line in s.strip().splitlines())


def show(s):
    st.markdown(html(s), unsafe_allow_html=True)


def apply_style(hide_sidebar=False):
    css = CSS + (HIDE_SIDEBAR if hide_sidebar else "")
    st.markdown("<style>" + html(css) + "</style>", unsafe_allow_html=True)


def page_header(title, subtitle=""):
    sub = f"<p>{subtitle}</p>" if subtitle else ""
    show(f'<div class="tw-page-head"><h1>{title}</h1>{sub}</div>')


def section(title):
    show(f'<div class="tw-section">{title}</div>')


def metric_card(col, label, value, hint="", icon="•", bad=False):
    col.markdown(html(f'''<div class="tw-stat{" bad" if bad else ""}"><div class="tw-stat-top"><div class="tw-stat-ico">{icon}</div>{label}</div>
    <div class="tw-stat-val">{value}</div><div class="tw-stat-hint">{hint}</div></div>'''), unsafe_allow_html=True)


_HAS_UCW = "use_container_width" in inspect.signature(st.dataframe).parameters


def table(data, **kw):
    # Works on old and new Streamlit versions (use_container_width was replaced by width="stretch").
    if _HAS_UCW:
        kw["use_container_width"] = True
    return st.dataframe(data, hide_index=True, **kw)


KEYS_ART = '''<div class="tw-keys">
<div class="tw-row"><div class="tw-key">T</div><div class="tw-key">Y</div><div class="tw-key">P</div><div class="tw-key">E</div></div>
<div class="tw-row off"><div class="tw-key hot">W</div><div class="tw-key">I</div><div class="tw-key">S</div><div class="tw-key">E</div></div>
<div class="tw-row"><div class="tw-key space">52 WPM &nbsp;•&nbsp; 98% accuracy</div></div>
</div>'''
