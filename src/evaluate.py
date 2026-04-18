import mlflow
import joblib
from src.preprocess import load_data, preprocess
from sklearn.metrics import mean_squared_error

def evaluate():
    model = joblib.load("models/model.pkl")
    df = load_data("data/test.csv")
    X, y = preprocess(df)
    
    preds = model.predict(X)
    mse = mean_squared_error(y, preds)
    print(f"MSE: {mse}")

if __name__ == "__main__":
    evaluate()
