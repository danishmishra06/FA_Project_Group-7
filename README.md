# Analytics & Finance Project Hub

A Streamlit app that provides a navigable library of the Jupyter notebooks in this repository.

## Repository structure

```text
.
├── app.py
├── requirements.txt
├── README.md
├── algorithmic_trading.ipynb
├── Decision_Tree_Banking_Analytics.ipynb
├── distributed_lag_model.ipynb
├── Goal_Programming_Banking_Portfolio.ipynb
├── logistic_regression.ipynb
├── portfolio_analysis.ipynb
├── Random_Forest_Banking_Analytics.ipynb
└── data/
    └── Group7_FA_Tanya.xlsx   # add this source workbook if permitted
```

## Run locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

## Deploy with Streamlit Community Cloud

1. Push this folder and all seven notebooks to a GitHub repository.
2. Add any permitted source datasets to the repository (the app can show/download CSV and Excel files).
3. In Streamlit Community Cloud, choose **New app**.
4. Select the GitHub repository, branch, and `app.py` as the main file.
5. Deploy.

## Important

The app renders notebook markdown, code, and saved cell outputs; it does **not** execute notebook cells. The original notebooks include Google Colab-oriented setup/upload code and refer to `Group7_FA_Tanya.xlsx`. For analysis reproduction, adapt those notebook cells for local/Streamlit file paths and add the workbook to `data/` (or upload it through an app feature). Check that you have permission to publish the workbook before committing it to a public repository.

Some notebooks download market price data using `yfinance`, which requires internet access when the notebook is run.
