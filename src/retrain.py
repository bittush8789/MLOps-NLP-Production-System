import os
from src.train import train
from src.evaluate import evaluate

def run_retraining():
    print("Pulling new data from DVC... (Skipped for local testing)")
    # os.system("dvc pull")
    
    print("Starting retraining pipeline...")
    train()
    evaluate()
    print("Retraining completed.")

if __name__ == "__main__":
    run_retraining()
