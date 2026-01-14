CREATE DATABASE transactions_db;

CREATE TABLE transactions (
    transaction_id INT PRIMARY KEY,
    user_id INT,
    amount FLOAT,
    transaction_type VARCHAR(10),
    transaction_date DATE
);
