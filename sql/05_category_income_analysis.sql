-- Stage 3: category-level expense and income analysis.
-- Amounts remain positive in the source data. The percentage is each
-- category's contribution to its relevant total for the full imported period.

USE finance_portfolio;

-- Expenses by category.
SELECT
    category,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_amount,
    ROUND(AVG(amount), 2) AS average_amount,
    ROUND(
        100.0 * SUM(amount)
            / NULLIF((
                SELECT SUM(amount)
                FROM transactions
                WHERE transaction_type = 'Expense'
            ), 0),
        2
    ) AS percentage_of_expense_total
FROM transactions
WHERE transaction_type = 'Expense'
GROUP BY category
ORDER BY total_amount DESC, category;

-- Income by source category (Salary and Freelance).
SELECT
    category AS income_source,
    COUNT(*) AS transaction_count,
    ROUND(SUM(amount), 2) AS total_amount,
    ROUND(AVG(amount), 2) AS average_amount,
    ROUND(
        100.0 * SUM(amount)
            / NULLIF((
                SELECT SUM(amount)
                FROM transactions
                WHERE transaction_type = 'Income'
            ), 0),
        2
    ) AS percentage_of_income_total
FROM transactions
WHERE transaction_type = 'Income'
GROUP BY category
ORDER BY total_amount DESC, income_source;
