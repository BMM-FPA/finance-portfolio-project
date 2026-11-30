-- Stage 3: load the synthetic CSV into finance_portfolio.transactions.
-- Before running: replace the placeholder below with the full path to your
-- local copy of data/synthetic_transactions.csv. See sql/README.md for Windows
-- path examples and MySQL Workbench LOCAL INFILE setup.
--
-- This script appends records; it does not truncate or delete existing data.
-- Do not rerun it against already-imported IDs: transaction_id is the primary
-- key. Review warnings and run the validation script after importing.

USE finance_portfolio;

LOAD DATA LOCAL INFILE 'REPLACE_WITH_FULL_LOCAL_PATH_TO_synthetic_transactions.csv'
INTO TABLE transactions
CHARACTER SET utf8mb4
FIELDS TERMINATED BY ','
OPTIONALLY ENCLOSED BY '"'
LINES TERMINATED BY '\n'
IGNORE 1 LINES
(
    transaction_id,
    @transaction_date,
    description,
    category,
    amount,
    @transaction_type
)
SET
    transaction_date = STR_TO_DATE(TRIM(@transaction_date), '%Y-%m-%d'),
    transaction_type = TRIM(@transaction_type);

-- Check warnings immediately after the import. Resolve any warnings before
-- treating the import as successful.
SHOW WARNINGS;

-- A result of 1000 is expected for a fresh import of the provided dataset.
SELECT COUNT(*) AS rows_currently_in_transactions
FROM transactions;
