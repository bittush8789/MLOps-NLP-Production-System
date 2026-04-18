import pandas as pd
from sklearn.preprocessing import StandardScaler
import joblib
import yaml

with open("config.yaml", "r") as f:
    config = yaml.safe_load(f)

def load_data(filepath):
    return pd.read_csv(filepath)

def preprocess(df):
    target_col = config['data']['target']
    X = df.drop(columns=[target_col])
    y = df[target_col]
    
    scaler = StandardScaler()
    X_scaled = scaler.fit_transform(X)
    
    joblib.dump(scaler, "models/scaler.pkl")
    return X_scaled, y

if __name__ == "__main__":
    df = load_data("data/raw.csv")
    X, y = preprocess(df)
