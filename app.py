from pathlib import Path
import base64
import html
import nbformat
import streamlit as st

ROOT = Path(__file__).resolve().parent

PROJECT_INFO = {
    "algorithmic_trading.ipynb": {
        "title": "Algorithmic Trading",
        "category": "Quantitative Finance",
        "tag": "TRADING STRATEGY",
        "description": "Explore market signals, trading indicators and strategy logic through a structured notebook walkthrough.",
        "icon": "↗",
        "accent": "#67E8C4",
        "objective": "Study rule-based trading signals and the logic used to evaluate a trading strategy.",
    },
    "Decision_Tree_Banking_Analytics.ipynb": {
        "title": "Decision Tree – Banking Analytics",
        "category": "Machine Learning",
        "tag": "CLASSIFICATION",
        "description": "Explore decision-tree modelling applied to banking analytics and financial metrics.",
        "icon": "⌘",
        "accent": "#8DB8FF",
        "objective": "Understand how a decision-tree model segments observations and supports classification.",
    },
    "distributed_lag_model.ipynb": {
        "title": "Distributed Lag Model",
        "category": "Econometrics",
        "tag": "TIME-SERIES ECONOMETRICS",
        "description": "Examine lagged relationships and the impact of past values in an econometric model.",
        "icon": "⌁",
        "accent": "#D0A7FF",
        "objective": "Investigate how current outcomes may be associated with values from previous periods.",
    },
    "Goal_Programming_Banking_Portfolio.ipynb": {
        "title": "Goal Programming – Banking Portfolio",
        "category": "Portfolio Optimisation",
        "tag": "OPTIMISATION",
        "description": "Explore goal-programming methods for portfolio allocation and competing financial objectives.",
        "icon": "◎",
        "accent": "#FFC98A",
        "objective": "Explore portfolio decisions under multiple goals and constraints.",
    },
    "logistic_regression.ipynb": {
        "title": "Logistic Regression",
        "category": "Machine Learning",
        "tag": "PREDICTIVE MODELLING",
        "description": "Explore logistic regression for binary classification and financial prediction.",
        "icon": "⌗",
        "accent": "#8DB8FF",
        "objective": "Understand how a logistic regression model estimates the probability of a binary outcome.",
    },
    "portfolio_analysis.ipynb": {
        "title": "Portfolio Analysis",
        "category": "Quantitative Finance",
        "tag": "RISK & RETURN",
        "description": "Review portfolio risk, return, diversification and optimisation concepts.",
        "icon": "◫",
        "accent": "#67E8C4",
        "objective": "Compare portfolio risk and return characteristics to support investment analysis.",
    },
    "Random_Forest_Banking_Analytics.ipynb": {
        "title": "Random Forest – Banking Analytics",
        "category": "Machine Learning",
        "tag": "ENSEMBLE LEARNING",
        "description": "Explore random-forest classification and model interpretation for banking analytics.",
        "icon": "✳",
        "accent": "#8DB8FF",
        "objective": "Understand how an ensemble of decision trees can be used for classification.",
    },
}

st.set_page_config(
    page_title="Group 7 | Financial Analytics",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@400;500;600;700;800&display=swap');
:root {
  --ink: #eaf0fa; --muted: #9aa9bf; --panel: #111d2d; --panel2: #16253a;
  --line: rgba(160,181,211,.15); --accent: #72e0c0; --blue: #8db8ff;
}
.stApp { background: radial-gradient(ellipse at 85% 0%, rgba(45,91,135,.20), transparent 35%), #081321; color: var(--ink); }
html, body, [class*="css"] { font-family: 'DM Sans', sans-serif; }
h1,h2,h3 { font-family: 'Manrope', sans-serif; letter-spacing: -.035em; color: #f2f6fc; }
p, li, label { color: #c4cfde; }
[data-testid="stHeader"] { background: rgba(8,19,33,.75); }
[data-testid="stSidebar"] { background: #0b1726; border-right: 1px solid var(--line); }
[data-testid="stSidebar"] * { color: #dce6f4; }
.block-container { max-width: 1320px; padding-top: 2.2rem; padding-bottom: 3rem; }
.hero {
  border: 1px solid rgba(141,184,255,.22); border-radius: 24px; padding: 34px 38px;
  background: linear-gradient(115deg, rgba(24,48,72,.98), rgba(14,30,48,.94) 60%, rgba(24,56,67,.86));
  box-shadow: 0 22px 65px rgba(0,0,0,.22); position: relative; overflow: hidden;
}
.hero:after { content:""; position:absolute; width:270px; height:270px; right:-55px; top:-115px;
  border:1px solid rgba(114,224,192,.22); border-radius:50%; box-shadow:0 0 0 28px rgba(114,224,192,.035),0 0 0 58px rgba(114,224,192,.025); }
.eyebrow { color:#82e7cb; font-size:.72rem; font-weight:700; letter-spacing:.18em; text-transform:uppercase; }
.hero-title { font-family:'Manrope',sans-serif; color:#f5f8fd; font-size:clamp(2rem,4vw,3.35rem); line-height:1.12; font-weight:800; margin:.65rem 0 .8rem; max-width:780px; }
.hero-copy { color:#b6c6d9; font-size:1.03rem; max-width:720px; line-height:1.7; }
.section-kicker { color:#82e7cb; font-size:.7rem; letter-spacing:.16em; font-weight:700; text-transform:uppercase; margin-bottom:.35rem; }
.section-title { font-family:'Manrope',sans-serif; font-size:1.55rem; color:#f1f5fb; font-weight:750; margin-bottom:.2rem; }
.subtle { color:#91a2b8; font-size:.92rem; }
.stat-card { background:linear-gradient(145deg,#14243a,#101d2f); border:1px solid var(--line); border-radius:16px; padding:18px 20px; min-height:106px; }
.stat-label { color:#9bacc2; font-size:.78rem; letter-spacing:.04em; }
.stat-value { color:#f1f6fd; font-family:'Manrope',sans-serif; font-size:1.9rem; font-weight:800; margin-top:5px; }
.project-card { background:linear-gradient(145deg,#14243a,#101c2c); border:1px solid rgba(160,181,211,.16);
  border-radius:18px; padding:21px 21px 16px; min-height:185px; margin-bottom:8px; transition:all .2s ease; }
.project-card:hover { border-color:rgba(114,224,192,.55); transform:translateY(-2px); }
.project-icon { display:inline-flex; width:39px; height:39px; align-items:center; justify-content:center; border-radius:12px;
  background:rgba(114,224,192,.10); color:#72e0c0; font-size:1.4rem; margin-bottom:14px; }
.project-tag { color:#8ea4bf; font-size:.65rem; letter-spacing:.13em; font-weight:700; }
.project-title { color:#f0f5fc; font-family:'Manrope',sans-serif; font-size:1.08rem; font-weight:750; margin:6px 0; }
.project-desc { color:#9eafc4; font-size:.84rem; line-height:1.55; min-height:44px; }
.detail-banner { background:linear-gradient(110deg,#152a42,#102033); border:1px solid var(--line); border-radius:20px; padding:25px 28px; }
.pill { display:inline-block; color:#82e7cb; background:rgba(114,224,192,.09); border:1px solid rgba(114,224,192,.2);
  border-radius:30px; padding:5px 10px; font-size:.68rem; letter-spacing:.1em; font-weight:700; }
div.stButton > button { border-radius:10px; border:1px solid rgba(114,224,192,.34); background:rgba(114,224,192,.08);
  color:#9af0d7; font-weight:650; transition:all .18s ease; }
div.stButton > button:hover { border-color:#72e0c0; background:rgba(114,224,192,.17); color:#eafff8; }
div[data-testid="stMetric"] { background:#14243a; border:1px solid var(--line); padding:13px 16px; border-radius:14px; }
div[data-testid="stMetricLabel"] { color:#9bacc2; }
div[data-testid="stMetricValue"] { color:#f1f6fd; }
.stTabs [data-baseweb="tab-list"] { gap:8px; border-bottom:1px solid var(--line); }
.stTabs [data-baseweb="tab"] { color:#9eafc4; padding:12px 16px; }
.stTabs [aria-selected="true"] { color:#82e7cb !important; border-bottom-color:#72e0c0 !important; }
div[data-testid="stExpander"] { border:1px solid var(--line); border-radius:12px; background:rgba(17,29,45,.55); }
hr { border-color:var(--line); }
footer { visibility:hidden; }
</style>
""", unsafe_allow_html=True)

def discover_notebooks():
    return sorted(
        [p for p in ROOT.glob("*.ipynb") if p.name in PROJECT_INFO],
        key=lambda p: PROJECT_INFO[p.name]["title"].lower()
    )

def render_saved_outputs(cell):
    for output in cell.get("outputs", []):
        output_type = output.get("output_type")
        data = output.get("data", {})
        if output_type == "stream":
            st.text(output.get("text", ""))
        elif output_type in ("execute_result", "display_data"):
            if "text/markdown" in data:
                st.markdown(data["text/markdown"])
            if "text/plain" in data:
                st.text(data["text/plain"])
            if "text/html" in data:
                st.html(data["text/html"])
            if "image/png" in data:
                try:
                    st.image(base64.b64decode(data["image/png"]))
                except Exception:
                    st.caption("Saved PNG output could not be displayed.")
            if "image/jpeg" in data:
                try:
                    st.image(base64.b64decode(data["image/jpeg"]))
                except Exception:
                    st.caption("Saved JPEG output could not be displayed.")
        elif output_type == "error":
            st.error(f"{output.get('ename', 'Error')}: {output.get('evalue', '')}")

notebooks = discover_notebooks()
if not notebooks:
    st.error("No project notebooks were found. Keep the seven .ipynb files in the same GitHub folder as app.py.")
    st.stop()

notebook_by_name = {p.name: p for p in notebooks}
page_options = ["Home"] + [p.name for p in notebooks]
if "selected_page" not in st.session_state or st.session_state.selected_page not in page_options:
    st.session_state.selected_page = "Home"

with st.sidebar:
    st.markdown('<div class="eyebrow">GROUP 7 • FINANCIAL ANALYTICS</div>', unsafe_allow_html=True)
    st.markdown("## Research Hub")
    st.caption("Explore the team's analytical projects.")
    st.divider()
    current_index = page_options.index(st.session_state.selected_page)
    chosen = st.selectbox(
        "NAVIGATION",
        page_options,
        index=current_index,
        format_func=lambda x: "⌂  Overview" if x == "Home" else f"{PROJECT_INFO[x]['icon']}  {PROJECT_INFO[x]['title']}",
    )
    if chosen != st.session_state.selected_page:
        st.session_state.selected_page = chosen
        st.rerun()
    st.divider()
    st.markdown("**PROJECT COLLECTION**")
    st.markdown(f"<span class='subtle'>{len(notebooks):02d} notebooks available</span>", unsafe_allow_html=True)
    st.markdown("---")
    st.caption("QUANTITATIVE FINANCE  ·  ECONOMETRICS  ·  MACHINE LEARNING")

if st.session_state.selected_page == "Home":
    st.markdown("""
    <div class="hero">
      <div class="eyebrow">GROUP 7  /  FINANCIAL ANALYTICS PROJECT</div>
      <div class="hero-title">Turning financial data into better decisions.</div>
      <div class="hero-copy">A curated workspace exploring quantitative finance, econometric modelling,
      machine learning and portfolio optimisation — bringing seven analytical projects together in one place.</div>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    categories = {}
    for item in PROJECT_INFO.values():
        categories[item["category"]] = categories.get(item["category"], 0) + 1
    c1, c2, c3, c4 = st.columns(4)
    for col, label, value in [
        (c1, "PROJECT NOTEBOOKS", f"{len(notebooks):02d}"),
        (c2, "ANALYTICAL DOMAINS", f"{len(categories):02d}"),
        (c3, "MACHINE LEARNING", f"{sum(1 for x in PROJECT_INFO.values() if x['category'] == 'Machine Learning'):02d}"),
        (c4, "FINANCE & PORTFOLIO", f"{sum(1 for x in PROJECT_INFO.values() if x['category'] in ['Quantitative Finance', 'Portfolio Optimisation']):02d}"),
    ]:
        col.markdown(f'<div class="stat-card"><div class="stat-label">{label}</div><div class="stat-value">{value}</div></div>', unsafe_allow_html=True)

    st.write("")
    st.markdown('<div class="section-kicker">EXPLORE THE WORK</div><div class="section-title">Project library</div><div class="subtle">Select a project to explore its objective, methodology, notebook and saved outputs.</div>', unsafe_allow_html=True)
    st.write("")
    cols = st.columns(2, gap="large")
    for i, path in enumerate(notebooks):
        info = PROJECT_INFO[path.name]
        with cols[i % 2]:
            st.markdown(
                f"""<div class="project-card">
                <div class="project-icon">{info['icon']}</div>
                <div class="project-tag">{html.escape(info['tag'])} &nbsp; / &nbsp; {html.escape(info['category'].upper())}</div>
                <div class="project-title">{html.escape(info['title'])}</div>
                <div class="project-desc">{html.escape(info['description'])}</div>
                </div>""",
                unsafe_allow_html=True,
            )
            if st.button("Explore project  →", key=f"open_{path.name}", use_container_width=True):
                st.session_state.selected_page = path.name
                st.rerun()

    st.write("")
    st.markdown('<div class="section-kicker">ABOUT THIS HUB</div><div class="section-title">One place for the complete analytical journey.</div>', unsafe_allow_html=True)
    st.markdown('<p class="subtle">Each project brings together its original notebook, code and any outputs saved during analysis. Use the project pages to review the workflow and findings.</p>', unsafe_allow_html=True)

else:
    selected_path = notebook_by_name[st.session_state.selected_page]
    info = PROJECT_INFO[selected_path.name]
    nb = nbformat.read(selected_path, as_version=4)
    code_count = sum(c.cell_type == "code" for c in nb.cells)
    markdown_count = sum(c.cell_type == "markdown" for c in nb.cells)

    st.markdown(f"""
    <div class="detail-banner">
      <span class="pill">{html.escape(info['tag'])}</span>
      <div class="section-title" style="font-size:2rem;margin-top:13px">{html.escape(info['title'])}</div>
      <div class="subtle">{html.escape(info['description'])}</div>
    </div>
    """, unsafe_allow_html=True)
    st.write("")
    m1, m2, m3 = st.columns(3)
    m1.metric("Notebook cells", len(nb.cells))
    m2.metric("Code cells", code_count)
    m3.metric("Markdown cells", markdown_count)

    overview_tab, notebook_tab, code_tab = st.tabs(["Project overview", "Notebook walkthrough", "Full source code"])
    with overview_tab:
        st.markdown('<div class="section-kicker">PROJECT BRIEF</div><div class="section-title">What this project explores</div>', unsafe_allow_html=True)
        st.write(info["objective"])
        st.markdown("#### Project details")
        st.write(f"**Analytical domain:** {info['category']}")
        st.write(f"**Notebook file:** `{selected_path.name}`")
        st.write(f"**Notebook structure:** {len(nb.cells)} cells, including {code_count} code cells and {markdown_count} markdown cells.")
        st.info("The app presents the notebook and its saved outputs. It does not execute notebook code. Run the notebook in Jupyter or Colab to reproduce the analysis.")
    with notebook_tab:
        st.markdown('<div class="section-kicker">ORIGINAL NOTEBOOK</div><div class="section-title">Analysis walkthrough</div>', unsafe_allow_html=True)
        for idx, cell in enumerate(nb.cells):
            if cell.cell_type == "markdown":
                if cell.source.strip():
                    with st.container():
                        st.markdown(cell.source)
            elif cell.cell_type == "code":
                with st.expander(f"View code cell {idx + 1}", expanded=False):
                    st.code(cell.source, language="python")
                    if cell.get("outputs"):
                        st.markdown("**Saved output**")
                        render_saved_outputs(cell)
    with code_tab:
        st.markdown('<div class="section-kicker">REPRODUCIBILITY</div><div class="section-title">Complete Python source</div>', unsafe_allow_html=True)
        code_blocks = [c.source for c in nb.cells if c.cell_type == "code" and c.source.strip()]
        st.code("\n\n# ── Next notebook cell ──────────────────────────\n\n".join(code_blocks), language="python")
        st.download_button(
            "Download original notebook",
            data=selected_path.read_bytes(),
            file_name=selected_path.name,
            mime="application/x-ipynb+json",
            use_container_width=False,
        )

    st.divider()
    st.caption("GROUP 7  •  FINANCIAL ANALYTICS PROJECT HUB")

st.markdown("<div style='text-align:center;color:#70839b;font-size:.75rem;padding-top:28px'>GROUP 7 · FINANCIAL ANALYTICS · PROJECT RESEARCH HUB</div>", unsafe_allow_html=True)
