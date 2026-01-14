# Cloud-Based Transaction Data Pipeline

## 📌 Project Overview

This project demonstrates a **simple end-to-end ETL (Extract, Transform, Load) pipeline** using **Python, SQL (MySQL), and AWS**.

The pipeline:

1. Extracts raw transaction data from a CSV file
2. Cleans and transforms the data using Python (Pandas)
3. Loads the cleaned data into a MySQL database
4. Runs analytical SQL queries
5. Uploads the processed data to **AWS S3** for cloud storage

This project is designed for **fresher-level Data Engineer roles** and showcases core data engineering concepts.

---

## 🧠 Architecture

```
Raw CSV Data
     ↓
Python (Pandas) – Data Cleaning
     ↓
MySQL – Structured Storage
     ↓
AWS S3 – Cloud Storage
```

---

## 🛠️ Technologies Used

* **Python 3.x**
* **Pandas** (data processing)
* **MySQL** (relational database)
* **AWS S3** (cloud storage)
* **Boto3** (AWS SDK for Python)

---

## 📂 Project Structure

```
data-engineering-pipeline/
│
├── data/
│   ├── raw/
│   │   └── transactions.csv
│   └── processed/
│       └── cleaned_transactions.csv
│
├── scripts/
│   ├── extract.py
│   ├── transform.py
│   ├── load_mysql.py
│   ├── upload_s3.py
│
├── sql/
│   └── queries.sql
│
├── config/
│   └── db_config.py
│
├── requirements.txt
└── README.md
```

---

## ⚙️ Prerequisites

Before starting, ensure you have:

* Python 3.x installed
* MySQL installed and running
* AWS account (Free Tier is enough)
* AWS CLI installed

---

## 🚀 Setup Instructions (From Beginning)

### 1️⃣ Clone / Create Project Folder

```bash
mkdir data-engineering-pipeline
cd data-engineering-pipeline
```

Create folders as per the project structure.

---

### 2️⃣ Install Python Dependencies

```bash
pip install pandas mysql-connector-python boto3
```

(Optional – generate requirements file)

```bash
pip freeze > requirements.txt
```

---

### 3️⃣ Prepare Dataset

Create the file:

```
data/raw/transactions.csv
```

Sample data:

```csv
transaction_id,user_id,amount,transaction_type,transaction_date
1,101,500,credit,2024-01-01
2,102,1000,debit,2024-01-02
3,103,,credit,2024-01-03
4,101,700,debit,2024-01-04
5,104,1200,credit,2024-01-05
6,102,-300,debit,2024-01-06
7,105,900,credit,
```

---

### 4️⃣ MySQL Setup

Login to MySQL:

```bash
mysql -u root -p
```

Run the following SQL:

```sql
CREATE DATABASE transactions_db;

USE transactions_db;

CREATE TABLE transactions (
    transaction_id INT PRIMARY KEY,
    user_id INT,
    amount FLOAT,
    transaction_type VARCHAR(10),
    transaction_date DATE
);
```

Update database credentials in:

```
config/db_config.py
```

---

### 5️⃣ AWS Configuration

#### Create S3 Bucket

* Login to AWS Console
* Create an S3 bucket (example: `ituring-data-pipeline`)

#### Configure AWS CLI

```bash
aws configure
```

Enter:

* AWS Access Key
* AWS Secret Key
* Region (e.g. ap-south-1)

---

## ▶️ How to Run the Pipeline

Navigate to the `scripts` folder:

```bash
cd scripts
```

### Step 1: Extract Data

```bash
python extract.py
```

**Output:** Displays raw transaction data in terminal.

---

### Step 2: Transform Data

```bash
python transform.py
```

**Output:**

* Creates cleaned file:

```
data/processed/cleaned_transactions.csv
```

* Removes null and invalid records

---

### Step 3: Load Data into MySQL

```bash
python load_mysql.py
```

**Output:**

* Cleaned data inserted into MySQL table

Verify:

```sql
SELECT * FROM transactions;
```

---

### Step 4: Run SQL Analytics

Run queries from:

```
sql/queries.sql
```

Example:

```sql
SELECT user_id, SUM(amount) AS total_amount
FROM transactions
GROUP BY user_id;
```

---

### Step 5: Upload to AWS S3

Edit bucket name in `upload_s3.py`, then run:

```bash
python upload_s3.py
```

**Output:**

* `cleaned_transactions.csv` uploaded to AWS S3

---

## 📊 Final Output Summary

| Stage     | Result                        |
| --------- | ----------------------------- |
| Extract   | Raw CSV loaded into DataFrame |
| Transform | Cleaned CSV file              |
| Load      | Data stored in MySQL          |
| Query     | Aggregated insights           |
| Store     | Data uploaded to AWS S3       |

---

## 🗣️ Interview Explanation

> “I built an end-to-end ETL pipeline where transaction data is extracted from CSV, cleaned using Python Pandas, stored in MySQL using SQL, and finally uploaded to AWS S3 for scalable cloud storage.”

---

## ✅ Key Concepts Demonstrated

* ETL Pipeline Design
* Data Cleaning & Validation
* SQL Aggregations
* Cloud Storage using AWS S3
* Python-based
