# Sentry | Fraud Review Console

An interactive Streamlit console for scoring and triaging potentially fraudulent credit card transactions using a tuned XGBoost model.

**Live Demo:** https://sentry-fraud-detection.streamlit.app/

## What It Does
- **Single Transaction Scoring:** Test preset profiles (*Typical purchase*, *Late-night, high-value*, *Rapid repeat charges*) or enter raw `V1`–`V28` features directly.
- **Review Queue:** Scores a batch of synthetic demo transactions and ranks them from highest to lowest fraud probability.
- **Transparent Limitations:** Explains why per-feature plain-English breakdowns aren't shown (`V1`–`V28` are PCA-transformed and anonymized).

## Model & Dataset
- **Model:** XGBoost (tuned) with saved `StandardScaler` artifacts for `Amount` and `Time`
- **Test Set F1 Score:** `0.847`
- **Dataset:** ULB Machine Learning Group public Credit Card Fraud dataset (`284,807` transactions, `0.17%` fraud)

> Educational / portfolio demo built on a public dataset — not connected to any real institution's live transaction data.

## Tech Stack
- **Python** `3.14`
- **Streamlit** `1.58.0`
- **XGBoost** `3.3.0`
- **scikit-learn** `1.9.0`
- **pandas** `3.0.3` / **numpy** `2.4.6` / **joblib** `1.5.3`

## Repository Structure
- `app.py` — Streamlit UI, preset scoring, and synthetic Review Queue
- `creditcard_xgboost.pkl` — Trained XGBoost model
- `creditcard_amount_scaler.pkl` / `creditcard_time_scaler.pkl` — Saved scalers
- `train_pipeline.ipynb` / `main.ipynb` — Training and exploration notebooks
- `requirements.txt` — Pinned Python dependencies

*(The raw `data/creditcard.csv` dataset is excluded via `.gitignore` because it exceeds GitHub's 100 MB file limit; `app.py` does not require it to run.)*

## Run Locally
```bash
git clone [https://github.com/ravisingh110705-ml/sentry-fraud-detection.git](https://github.com/ravisingh110705-ml/sentry-fraud-detection.git)
cd sentry-fraud-detection
pip install -r requirements.txt
streamlit run app.py
