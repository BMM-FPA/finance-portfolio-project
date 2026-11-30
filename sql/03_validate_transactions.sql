-- Stage 3: readable post-import data-quality checks.
-- Each result reports PASS or REVIEW plus the observed value(s).

USE finance_portfolio;

-- The supplied dataset contains exactly 1,000 data rows.
SELECT
    'Expected 1000 transaction rows' AS check_name,
    COUNT(*) AS observed_rows,
    CASE WHEN COUNT(*) = 1000 THEN 'PASS' ELSE 'REVIEW' END AS status
FROM transactions;

-- The primary key prevents duplicate IDs; this query independently reports
-- how many IDs appear more than once (zero is expected).
SELECT
    'Duplicate transaction IDs' AS check_name,
    COUNT(*) AS duplicate_id_groups,
    CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'REVIEW' END AS status
FROM (
    SELECT transaction_id
    FROM transactions
    GROUP BY transaction_id
    HAVING COUNT(*) > 1
) AS duplicate_ids;

-- Required fields should not be NULL or empty/whitespace-only.
SELECT
    'Missing required values' AS check_name,
    COUNT(*) AS rows_with_missing_values,
    CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'REVIEW' END AS status
FROM transactions
WHERE transaction_id IS NULL OR TRIM(transaction_id) = ''
   OR transaction_date IS NULL
   OR description IS NULL OR TRIM(description) = ''
   OR category IS NULL OR TRIM(category) = ''
   OR amount IS NULL
   OR transaction_type IS NULL OR TRIM(transaction_type) = '';

-- The supplied data covers 2025 and includes at least one transaction in
-- every month. The date range and distinct-month count are shown for review.
SELECT
    'Dates cover all months of 2025' AS check_name,
    MIN(transaction_date) AS earliest_date,
    MAX(transaction_date) AS latest_date,
    COUNT(DISTINCT CASE
        WHEN YEAR(transaction_date) = 2025 THEN MONTH(transaction_date)
    END) AS months_in_2025,
    CASE
        WHEN MIN(transaction_date) >= '2025-01-01'
         AND MAX(transaction_date) <= '2025-12-31'
         AND COUNT(DISTINCT CASE
             WHEN YEAR(transaction_date) = 2025 THEN MONTH(transaction_date)
         END) = 12
         AND COUNT(CASE WHEN YEAR(transaction_date) <> 2025 THEN 1 END) = 0
        THEN 'PASS'
        ELSE 'REVIEW'
    END AS status
FROM transactions;

-- Database CHECK constraints enforce these rules on MySQL 8.0.16+; these
-- queries also make the observed counts visible after import.
SELECT
    'Non-positive amounts' AS check_name,
    COUNT(*) AS invalid_rows,
    CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'REVIEW' END AS status
FROM transactions
WHERE amount <= 0;

SELECT
    'Unapproved transaction types' AS check_name,
    COUNT(*) AS invalid_rows,
    CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'REVIEW' END AS status
FROM transactions
WHERE transaction_type NOT IN ('Income', 'Expense');

SELECT
    'Unapproved categories' AS check_name,
    COUNT(*) AS invalid_rows,
    CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'REVIEW' END AS status
FROM transactions
WHERE category NOT IN (
    'Salary', 'Freelance', 'Housing', 'Utilities', 'Food',
    'Transport', 'Insurance', 'Entertainment', 'Health', 'Other'
);

SELECT
    'Category and transaction type mapping' AS check_name,
    COUNT(*) AS invalid_rows,
    CASE WHEN COUNT(*) = 0 THEN 'PASS' ELSE 'REVIEW' END AS status
FROM transactions
WHERE NOT (
    (category IN ('Salary', 'Freelance') AND transaction_type = 'Income')
    OR
    (category IN (
        'Housing', 'Utilities', 'Food', 'Transport', 'Insurance',
        'Entertainment', 'Health', 'Other'
    ) AND transaction_type = 'Expense')
);
