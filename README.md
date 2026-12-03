# Finance Analytics Portfolio Project

Overview

This project demonstrates an end-to-end finance analytics workflow using MySQL, Python, Excel and Power BI.

The analysis uses 1,000 reproducible synthetic transactions covering January to December 2025. It examines monthly income, expenses, net cash flow, spending categories and income sources while demonstrating data validation, financial analysis, visualisation and reporting capabilities.

No real or sensitive financial information is used.

Business Questions

The project addresses the following questions:

How do income and expenses change across the year?

What is the resulting monthly and annual net cash flow?

Which categories account for the highest expenditure?

What are the principal income sources?

How can the same financial dataset be analysed consistently across SQL, Python, Excel and Power BI?

Key Results

Transactions analysed: 1,000
Analysis period: January to December 2025

Total income: 91,454.53

Total expenses: 132,025.32

Net cash flow: -40,570.79

Income transactions: 56

Expense transactions: 944

Income sources: Salary and Freelance

Expense categories: Housing, Utilities, Food, Transport, Insurance, Entertainment, Health and Other
The negative annual net cash flow indicates that total expenses exceeded total income during the synthetic analysis period.

Tools and Skills

MySQL

Schema and table creation, Primary keys and data-quality constraints, CSV data import, Post-import validation, Monthly cash-flow analysis, Month-over-month analysis, Expense-category and income-source analysis.

Python

Data loading and validation with pandas, Date and financial-data preparation, Monthly income, expense and net-cash-flow analysis, Expense-category and income-source summaries, Data visualisation with Matplotlib, Reproducible notebook workflow,Findings and limitations documentation.

Microsoft Excel

Power Query CSV import,Excel Tables and calculated columns, PivotTables, Net-cash-flow and month-over-month formulas, Expense and income analysis, KPI reporting, Interactive dashboard development
Source, assumption and limitation notes.

Power BI

DAX measures, KPI cards, Monthly trend analysis, Expense-category visualisation, Month and category slicers, Interactive dashboard design, Cross-tool financial-result validation.

Core Metrics

Total Income

Sum of transactions classified as Income.

Total Expenses

Sum of transactions classified as Expense.

Net Cash Flow

Net Cash Flow = Total Income - Total Expenses.

Month-over-Month Change

Current Month Net Cash Flow - Previous Month Net Cash Flow

Repository Structure

finance-portfolio-project/
│

├── .github/

│   └── agents/

│       └── finance-portfolio-coach.agent.md

│

├── data/

│   ├── README.md

│   ├── synthetic_transactions.csv

│   └── validation_log.txt
│


├── scripts/
│   └── generate_synthetic_transactions.py
│


├── sql/


│   ├── 01_create_schema.sql


│   ├── 02_import_transactions.sql


│   ├── 03_validate_transactions.sql


│   ├── 04_monthly_cash_flow.sql


│   ├── 05_category_income_analysis.sql


│   └── README.md
│



├── python/

│   ├── financial_analysis.ipynb

│   └── README.md
│


├── excel/

│   ├── finance_analysis.xlsx

│   └── README.md
│


├── power-bi/

│   ├── finance_analysis.pbix

│   └── README.md
│
└── README.md

# Project Workflow
1. Data Generation
The Python generator creates exactly 1,000 synthetic transactions using a fixed random seed. It validates row count, unique transaction IDs, dates, required fields, positive amounts, approved categories and transaction classifications before saving the CSV.

2. SQL Analysis
The MySQL workflow creates the finance_portfolio schema and transactions table, imports the CSV, validates the imported data and performs monthly and category-level financial analysis.

3. Python Analysis
The Jupyter notebook validates and analyses the dataset, creates monthly and category summaries, produces charts and documents key findings and limitations.

4. Excel Analysis
The Excel workbook contains the transaction table, monthly summary, expense analysis, income analysis, formulas, PivotTables, dashboard and supporting notes.

5. Power BI Dashboard
The Power BI report presents Total Income, Total Expense and Net Cash Flow KPIs alongside monthly trends, category analysis and interactive slicers.

Reproduce the Dataset
From the repository root, run:

python3 scripts/generate_synthetic_transactions.py
If python3 is unavailable:

python scripts/generate_synthetic_transactions.py
A successful run creates:

data/synthetic_transactions.csv
and prints the validation results.

# How to Explore the Project
Review the dataset documentation in data/README.md.
Review and run the MySQL scripts in the sql/ folder.
Open the Python notebook at python/financial_analysis.ipynb.
Download the Excel workbook from excel/finance_analysis.xlsx.
Download the Power BI report from power-bi/finance_analysis.pbix.
Assumptions and Limitations
The dataset is entirely synthetic.
The analysis covers January to December 2025.
Income and expense amounts are stored as positive values.
transaction_type determines whether a transaction is income or expense.
Transfers, balances, taxes, investments and budget targets are outside the project scope.
The results are intended for educational and portfolio purposes and do not constitute financial advice.

# Professional Focus

# This project demonstrates practical capabilities relevant to:

Financial Planning and Analysis
Financial Controlling
Management Reporting
Accounting and Treasury Analysis
Finance Business Partnering
Data Analysis and Visualisation
Reporting Automation
Finance Transformation
