# Day 6 - Insurance Premium Category Predictor

## What I built
A FastAPI backend that predicts an insurance premium category (Low/Medium/High)
based on user details (age, weight, height, income, smoker status, city, occupation),
with a Streamlit frontend for user interaction.

## Files
- `InsurancePremiumPredictor/app.py` - FastAPI backend with `/predict` endpoint
- `InsurancePremiumPredictor/frontend.py` - Streamlit UI
- `InsurancePremiumPredictor/model.pkl` - trained model
- `InsurancePremiumPredictor/insurance-problem.ipynb` - model training/EDA notebook
- `InsurancePremiumPredictor/insurance.csv` - dataset used for training

## How to run
```bash
uvicorn app:app --reload
streamlit run frontend.py
```
