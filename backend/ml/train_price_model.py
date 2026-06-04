"""
Train a RandomForestRegressor to recommend selling price.
Input features: material_cost, labor_hours, category (one-hot)
Output: suggested selling price
"""
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
import joblib
import os

DATA_PATH = os.getenv('PRICE_TRAIN_CSV', 'data/price_training.csv')
MODEL_OUT = os.getenv('PRICE_MODEL_OUT', 'backend/ml/price_model.joblib')


def load_data(path=DATA_PATH):
    df = pd.read_csv(path)
    # Expect columns: material_cost, labor_hours, category, price
    return df


def train():
    df = load_data()
    X = df[['material_cost', 'labor_hours', 'category']]
    y = df['price']

    categorical_features = ['category']
    numeric_features = ['material_cost', 'labor_hours']

    cat_pipe = OneHotEncoder(handle_unknown='ignore')
    preproc = ColumnTransformer([
        ('cat', cat_pipe, categorical_features)
    ], remainder='passthrough')

    pipeline = Pipeline([
        ('pre', preproc),
        ('rf', RandomForestRegressor(n_estimators=100, random_state=42))
    ])

    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
    pipeline.fit(X_train, y_train)
    score = pipeline.score(X_test, y_test)
    print(f"Price model R^2 on test: {score:.4f}")
    os.makedirs(os.path.dirname(MODEL_OUT), exist_ok=True)
    joblib.dump(pipeline, MODEL_OUT)
    print(f"Saved model to {MODEL_OUT}")


if __name__ == '__main__':
    train()
