Synthetic Transaction Dataset
Purpose
This dataset supports a finance portfolio project demonstrating skills in Excel, SQL, Python, Power BI, financial analysis and management reporting.

The dataset is entirely synthetic. It does not contain real bank records, names, account details or other personal information. It is intended for educational and portfolio purposes only and should not be treated as financial advice.

Dataset Location
The Python generator creates the dataset at:

data/synthetic_transactions.csv

The generator is located at:

scripts/generate_synthetic_transactions.py

Generation Method
The dataset is generated using Python's standard library.

The generator uses the fixed random seed:

20250101

Using a fixed seed makes the dataset reproducible. Running the generator with the same code and seed should produce the same results.

Dataset Assumptions
The dataset contains exactly 1,000 synthetic transactions.
The analysis period is 1 January to 31 December 2025.
Transactions are included in every month.
One Salary transaction and one Housing transaction are created for each month.
Freelance income occurs occasionally.
Expense transactions vary by category and month.
A small synthetic uplift is applied to selected December expenses to demonstrate seasonal variation.
All transaction amounts are positive and shown to two decimal places.
Transaction type determines whether an amount is income or expense.
Transfers and account balances are excluded to avoid double-counting.
Fields
Field	Definition
transaction_id	Unique synthetic transaction identifier
transaction_date	Transaction date in YYYY-MM-DD format
description	Generic transaction description
category	Approved income or expense category
amount	Positive synthetic transaction amount
transaction_type	Either Income or Expense
Approved Categories
The approved categories are:

Salary
Freelance
Housing
Utilities
Food
Transport
Insurance
Entertainment
Health
Other
Category Rules
Salary and Freelance are classified as Income.
Housing, Utilities, Food, Transport, Insurance, Entertainment, Health and Other are classified as Expense.
Income and expense values are both stored as positive amounts.
Transaction type must not be inferred from the sign of the amount.
Metric Definitions
Monthly income: Sum of amounts classified as Income.
Monthly expenses: Sum of amounts classified as Expense.
Net cash flow: Monthly income minus monthly expenses.
Month-over-month change: Difference or percentage change compared with the previous month.
Category spending: Sum of expense amounts grouped by category.
Validation Checks
The Python generator validates that the dataset contains:

Exactly 1,000 rows
Exactly 1,000 unique transaction IDs
Dates between 1 January and 31 December 2025
Transactions in every month
No blank required fields
Positive amounts rounded to two decimal places
Only Income or Expense transaction types
Only approved categories
Correct category-to-transaction-type classifications
Generic descriptions with no personal or sensitive information
Exactly one Salary and one Housing transaction per month
If any validation fails, the generator stops with an error before replacing the output CSV.

How to Generate the Dataset
From the repository root, run:

python3 scripts/generate_synthetic_transactions.py

If python3 is unavailable, run:

python scripts/generate_synthetic_transactions.py
A successful run creates:


data/synthetic_transactions.csv

It should also print a validation summary beginning with:

Validation passed: data/synthetic_transactions.csv
Rows: 1000 | Unique IDs: 1000
Limitations
This dataset is designed for practising analytical and technical workflows. It does not represent a real person, household, company or financial benchmark.

The results should not be used for financial, tax, investment or budgeting advice.
