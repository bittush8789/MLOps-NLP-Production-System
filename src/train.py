import mlflow
import mlflow.sklearn
from sklearn.ensemble import RandomForestRegressor
from src.preprocess import load_data, preprocess
import yaml
import joblib

with open("config.yaml", "r") as f:
    config = yaml.safe_load(f)

def train():
    df = load_data("data/raw.csv")
    X, y = preprocess(df)
    
    mlflow.set_tracking_uri(config['mlflow']['tracking_uri'])
    mlflow.set_experiment(config['mlflow']['experiment_name'])
    
    with mlflow.start_run():
        params = config['model']['params']
        mlflow.log_params(params)
        
        model = RandomForestRegressor(**params)
        model.fit(X, y)
        
        mlflow.sklearn.log_model(model, "model")
        joblib.dump(model, "models/model.pkl")
        
        score = model.score(X, y)
        mlflow.log_metric("r2_score", score)

if __name__ == "__main__":
    train()
