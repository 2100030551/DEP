import os
import sys
import pandas as pd
import mysql.connector

# Add project root to PYTHONPATH
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.append(BASE_DIR)

from config.db_config import DB_CONFIG


def load_to_mysql(df):
    conn = mysql.connector.connect(**DB_CONFIG)
    cursor = conn.cursor()

    insert_query = """
    INSERT INTO transactions
    (transaction_id, user_id, amount, transaction_type, transaction_date)
    VALUES (%s, %s, %s, %s, %s)
    """

    data = [tuple(row) for _, row in df.iterrows()]
    cursor.executemany(insert_query, data)

    conn.commit()
    cursor.close()
    conn.close()


if __name__ == "__main__":
    file_path = os.path.join(
        BASE_DIR, "data", "processed", "cleaned_transactions.csv"
    )
    df = pd.read_csv(file_path)
    load_to_mysql(df)
