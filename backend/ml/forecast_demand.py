"""
Simple demand forecasting using historical monthly sales.
This script aggregates sales by month and fits a linear model on month index.
"""
import pandas as pd
import joblib
import os
from sklearn.linear_model import LinearRegression

DATA_PATH = os.getenv('DEMAND_SALES_CSV', 'data/monthly_sales.csv')
MODEL_OUT = os.getenv('DEMAND_MODEL_OUT', 'backend/ml/demand_model.joblib')


def load_data(path=DATA_PATH):
    df = pd.read_csv(path, parse_dates=['month'])
    return df


def train():
    df = load_data()
    df = df.sort_values('month')
    df['month_index'] = range(len(df))
    X = df[['month_index']]
    y = df['units']
    model = LinearRegression()
    model.fit(X, y)
    joblib.dump(model, MODEL_OUT)
    print(f"Saved demand model to {MODEL_OUT}")


def predict_next(model_path=MODEL_OUT, last_index=None):
    model = joblib.load(model_path)
    if last_index is None:
        raise ValueError('Provide last_index')
    next_idx = [[last_index + 1]]
    return float(model.predict(next_idx)[0])


if __name__ == '__main__':
    train()
