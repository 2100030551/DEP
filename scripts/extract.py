import pandas as pd
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def extract_data():
    file_path = os.path.join(BASE_DIR, "data", "raw", "transactions.csv")
    df = pd.read_csv(file_path)
    return df

if __name__ == "__main__":
    df = extract_data()
    print(df.head())
