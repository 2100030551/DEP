import os
import boto3
from dotenv import load_dotenv

load_dotenv()

bucket_name = os.getenv("AWS_BUCKET_NAME")

def upload_to_s3(file_path, object_name):
    s3 = boto3.client("s3")
    s3.upload_file(file_path, bucket_name, object_name)
    print(f"✅ Uploaded {object_name} to {bucket_name}")

if __name__ == "__main__":
    from pathlib import Path
    BASE_DIR = Path(__file__).resolve().parent.parent
    file_path = BASE_DIR / "data/processed/cleaned_transactions.csv"
    upload_to_s3(file_path, "cleaned_transactions.csv")
