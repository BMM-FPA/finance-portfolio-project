-- Stage 3: create the MySQL schema and transactions table.
-- Safe to rerun: CREATE DATABASE/TABLE IF NOT EXISTS preserves existing data.
-- If the table already exists, this script does not alter its definition.

CREATE DATABASE IF NOT EXISTS finance_portfolio
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_0900_ai_ci;

USE finance_portfolio;

CREATE TABLE IF NOT EXISTS transactions (
    transaction_id   VARCHAR(10)   NOT NULL,
    transaction_date DATE          NOT NULL,
    description      VARCHAR(100)  NOT NULL,
    category         VARCHAR(20)   NOT NULL,
    amount           DECIMAL(10,2) NOT NULL,
    transaction_type VARCHAR(10)   NOT NULL,

    CONSTRAINT pk_transactions
        PRIMARY KEY (transaction_id),

    CONSTRAINT chk_transactions_positive_amount
        CHECK (amount > 0),

    CONSTRAINT chk_transactions_type
        CHECK (transaction_type IN ('Income', 'Expense')),

    CONSTRAINT chk_transactions_category
        CHECK (category IN (
            'Salary', 'Freelance', 'Housing', 'Utilities', 'Food',
            'Transport', 'Insurance', 'Entertainment', 'Health', 'Other'
        )),

    CONSTRAINT chk_transactions_category_type
        CHECK (
            (category IN ('Salary', 'Freelance') AND transaction_type = 'Income')
            OR
            (category IN (
                'Housing', 'Utilities', 'Food', 'Transport', 'Insurance',
                'Entertainment', 'Health', 'Other'
            ) AND transaction_type = 'Expense')
        )
) ENGINE = InnoDB;

-- Confirm the active schema and the table definition.
SELECT DATABASE() AS active_schema;
SHOW CREATE TABLE transactions;
