from pathlib import Path
import base64
import json
import nbformat
import streamlit as st

# ------------------------------------------------------------
# Streamlit Analytics Project Explorer
# Place app.py and your .ipynb files in the same GitHub folder.
# Put supporting datasets in ./data (or the repository root).
# ------------------------------------------------------------

ROOT = Path(__file__).resolve().parent
DATA_DIR = ROOT / "data"

PROJECT_INFO = {
    "algorithmic_trading.ipynb": {
        "title": "Algorithmic Trading",
        "category": "Quantitative Finance",
        "description": "Trading indicators, buy/sell signals and backtesting.",
    },
    "Decision_Tree_Banking_Analytics.ipynb": {
        "title": "Decision Tree – Banking Analytics",
        "category": "Machine Learning",
        "description": "Decision-tree classification using banking financial metrics.",
    },
    "distributed_lag_model.ipynb": {
        "title": "Distributed Lag Model",
        "category": "Econometrics",
        "description": "A distributed-lag regression using bank and market returns.",
    },
    "Goal_Programming_Banking_Portfolio.ipynb": {
        "title": "Goal Programming – Banking Portfolio",
        "category": "Portfolio Optimisation",
        "description": "Weighted goal programming for bank portfolio allocation.",
    },
    "logistic_regression.ipynb": {
        "title": "Logistic Regression",
        "category": "Machine Learning",
        "description": "Classification of next-year positive stock returns.",
    },
    "portfolio_analysis.ipynb": {
        "title": "Portfolio Analysis",
        "category": "Quantitative Finance",
        "description": "Risk-return analysis, correlations and portfolio optimisation.",
    },
    "Random_Forest_Banking_Analytics.ipynb": {
        "title": "Random Forest – Banking Analytics",
        "category": "Machine Learning",
        "description": "Random-forest classification and feature importance.",
    },
}

st.set_page_config(
    page_title="Analytics & Finance Project Hub",
    page_icon="📊",
    layout="wide",
)

st.title("📊 Analytics & Finance Project Hub")
st.caption("A central library of analytics, econometrics, machine-learning and portfolio projects.")

notebooks = sorted(ROOT.glob("*.ipynb"))
if not notebooks:
    st.error("No Jupyter notebooks were found. Add your .ipynb files beside app.py in the GitHub repository.")
    st.stop()

# Sidebar navigation
labels = {}
for path in notebooks:
    info = PROJECT_INFO.get(path.name, {})
    labels[path.name] = info.get("title", path.stem.replace("_", " ").title())

with st.sidebar:
    st.header("Project navigation")
    selected_name = st.selectbox(
        "Choose a notebook",
        options=[p.name for p in notebooks],
        format_func=lambda name: labels[name],
    )
    st.divider()
    st.subheader("Repository contents")
    st.write(f"**Notebooks:** {len(notebooks)}")
    all_files = sorted(
        p for p in ROOT.rglob("*")
        if p.is_file() and ".git" not in p.parts and "__pycache__" not in p.parts
    )
    for file_path in all_files:
        st.caption(str(file_path.relative_to(ROOT)))

selected_path = ROOT / selected_name
info = PROJECT_INFO.get(selected_name, {})
nb = nbformat.read(selected_path, as_version=4)

# Overview metrics
col1, col2, col3 = st.columns(3)
col1.metric("Notebook cells", len(nb.cells))
col2.metric("Code cells", sum(c.cell_type == "code" for c in nb.cells))
col3.metric("Markdown cells", sum(c.cell_type == "markdown" for c in nb.cells))

st.header(info.get("title", selected_path.stem.replace("_", " ").title()))
if info.get("category"):
    st.markdown(f"**Category:** {info['category']}")
if info.get("description"):
    st.write(info["description"])

st.info(
    "This app displays the original notebook content and any outputs already saved in it. "
    "It does not execute notebook code. To run or reproduce an analysis, open the notebook "
    "in Jupyter/Colab and provide its required input data."
)

# Render notebook cells in their original order.
for index, cell in enumerate(nb.cells):
    with st.container(border=True):
        if cell.cell_type == "markdown":
            st.markdown(cell.source)
        elif cell.cell_type == "code":
            st.caption(f"Code cell {index + 1}")
            st.code(cell.source, language="python")
            # Show saved outputs without executing code.
            for output in cell.get("outputs", []):
                output_type = output.get("output_type")
                data = output.get("data", {})
                if output_type == "stream":
                    st.text(output.get("text", ""))
                elif output_type in ("execute_result", "display_data"):
                    if "text/plain" in data:
                        st.text(data["text/plain"])
                    if "text/markdown" in data:
                        st.markdown(data["text/markdown"])
                    if "text/html" in data:
                        st.html(data["text/html"])
                    if "image/png" in data:
                        try:
                            st.image(base64.b64decode(data["image/png"]))
                        except Exception:
                            st.caption("A saved PNG output could not be rendered.")
                    if "image/jpeg" in data:
                        try:
                            st.image(base64.b64decode(data["image/jpeg"]))
                        except Exception:
                            st.caption("A saved JPEG output could not be rendered.")
                elif output_type == "error":
                    st.error(f"{output.get('ename', 'Error')}: {output.get('evalue', '')}")

# Supporting data files and download links
st.divider()
st.subheader("Supporting files in this repository")
data_files = [
    p for p in ROOT.rglob("*")
    if p.is_file()
    and p.suffix.lower() in {".csv", ".xlsx", ".xls", ".parquet", ".json", ".txt", ".pdf"}
    and ".git" not in p.parts
]
if data_files:
    for file_path in sorted(data_files):
        relative = file_path.relative_to(ROOT)
        with open(file_path, "rb") as f:
            st.download_button(
                label=f"⬇️ {relative}",
                data=f.read(),
                file_name=file_path.name,
                key=f"download_{relative}",
            )
else:
    st.warning(
        "No supporting dataset files (.xlsx, .csv, etc.) were found. "
        "Some notebooks refer to Group7_FA_Tanya.xlsx; add that workbook to the repository "
        "(preferably inside a data/ folder) if you want the dataset available alongside the app."
    )

st.caption("To add another project, upload its .ipynb file to this repository. It will appear in the navigation automatically.")
