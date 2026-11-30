-- Stage 3: monthly cash flow and month-over-month movement.
-- Month-over-month changes below are calculated separately for income,
-- expenses, and net cash flow. Percentage changes are percentages (not
-- fractions). The first month has no prior month, so its changes are NULL.
-- If the prior month's value is zero, the percentage change is NULL rather
-- than dividing by zero.

USE finance_portfolio;

WITH monthly_totals AS (
    SELECT
        DATE_FORMAT(transaction_date, '%Y-%m') AS month,
        SUM(CASE WHEN transaction_type = 'Income' THEN amount ELSE 0 END)
            AS income,
        SUM(CASE WHEN transaction_type = 'Expense' THEN amount ELSE 0 END)
            AS expenses
    FROM transactions
    GROUP BY DATE_FORMAT(transaction_date, '%Y-%m')
),
monthly_cash_flow AS (
    SELECT
        month,
        income,
        expenses,
        income - expenses AS net_cash_flow
    FROM monthly_totals
),
with_previous_month AS (
    SELECT
        month,
        income,
        expenses,
        net_cash_flow,
        LAG(income) OVER (ORDER BY month) AS previous_income,
        LAG(expenses) OVER (ORDER BY month) AS previous_expenses,
        LAG(net_cash_flow) OVER (ORDER BY month) AS previous_net_cash_flow
    FROM monthly_cash_flow
)
SELECT
    month,
    ROUND(income, 2) AS income,
    ROUND(expenses, 2) AS expenses,
    ROUND(net_cash_flow, 2) AS net_cash_flow,
    ROUND(income - previous_income, 2) AS income_mom_value_change,
    ROUND(
        100.0 * (income - previous_income) / NULLIF(previous_income, 0),
        2
    ) AS income_mom_percentage_change,
    ROUND(expenses - previous_expenses, 2) AS expenses_mom_value_change,
    ROUND(
        100.0 * (expenses - previous_expenses) / NULLIF(previous_expenses, 0),
        2
    ) AS expenses_mom_percentage_change,
    ROUND(net_cash_flow - previous_net_cash_flow, 2)
        AS net_cash_flow_mom_value_change,
    ROUND(
        100.0 * (net_cash_flow - previous_net_cash_flow)
            / NULLIF(previous_net_cash_flow, 0),
        2
    ) AS net_cash_flow_mom_percentage_change
FROM with_previous_month
ORDER BY month;
