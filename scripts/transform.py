import pandas as pd

def clean_data(df):
    df = df.dropna()
    df = df[df["amount"] > 0]
    df["transaction_date"] = pd.to_datetime(df["transaction_date"])
    return df

if __name__ == "__main__":
    df = pd.read_csv("../data/raw/transactions.csv")
    cleaned_df = clean_data(df)
    cleaned_df.to_csv("../data/processed/cleaned_transactions.csv", index=False)
