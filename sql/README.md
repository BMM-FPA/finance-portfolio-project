# Stage 3: MySQL 8.0 analysis workflow

This folder contains MySQL 8.0 scripts for the synthetic transaction CSV. They use the `finance_portfolio` schema and one table, `transactions`. The SQL is intended for MySQL 8.0.16 or later so that `CHECK` constraints are enforced.

## Files and run order

1. `01_create_schema.sql` — creates the schema and table if they do not already exist. It does not drop, truncate, or replace existing data. If a table already exists, `CREATE TABLE IF NOT EXISTS` does not change that table's definition.
2. `02_import_transactions.sql` — appends CSV rows to the table. Edit the placeholder path before running. Do not run it a second time on the same IDs; `transaction_id` is the primary key.
3. `03_validate_transactions.sql` — displays individual data-quality checks with observed results and PASS/REVIEW status.
4. `04_monthly_cash_flow.sql` — reports income, expenses, net cash flow, and month-over-month value and percentage changes for all three measures.
5. `05_category_income_analysis.sql` — reports transaction count, total, average, and percentage of the relevant period total for expenses by category and income by source.

## MySQL Workbench setup and execution

1. Open a MySQL Workbench connection to your MySQL 8.0 server.
2. In a query tab, run the following setup checks and review the returned version and setting:

   ```sql
   SELECT VERSION();
   SHOW GLOBAL VARIABLES LIKE 'local_infile';
   SHOW SESSION VARIABLES LIKE 'local_infile';
   ```

   `CHECK` constraints are enforced by MySQL beginning with 8.0.16. `local_infile` must be enabled for the server and permitted by the client connection for `LOAD DATA LOCAL INFILE`. If it is disabled, have an administrator enable the server setting as appropriate, then reconnect using a Workbench connection that allows local infile. Do not change server settings unless you have permission to do so.

3. Open and execute `01_create_schema.sql` first. The script selects the new schema and displays its table definition.
4. Open `02_import_transactions.sql`. Replace the entire placeholder string in `LOAD DATA LOCAL INFILE` with the full path to your local copy of `data/synthetic_transactions.csv`, then execute the statement. In Workbench, the local infile client option may be available in the connection's **Advanced** settings; if necessary, add `OPT_LOCAL_INFILE=1`, reconnect, and check the local-infile settings again. Workbench versions and connection methods may expose this option differently.
5. Run `SHOW WARNINGS` results from the import and resolve any warnings. A fresh import should yield 1,000 transaction rows. Run `03_validate_transactions.sql`; expected checks should report PASS. The supplied data covers every month of 2025.
6. Run `04_monthly_cash_flow.sql` and `05_category_income_analysis.sql` to review the analysis results.

## Editing the CSV path

The import script intentionally contains a placeholder, not a personal path. Replace it with the path on your own computer.

- **Windows:** use forward slashes in the SQL string, for example `C:/Users/your-Windows-login/Downloads/synthetic_transactions.csv`. Replace `your-Windows-login` and the rest of the example with your actual path; do not copy the example literally. Forward slashes avoid needing to escape Windows backslashes in a SQL string. If you use backslashes, escape them (for example, `C:\\folder\\file.csv` in SQL text).
- **macOS/Linux:** use an absolute path such as `/home/your-login/project/data/synthetic_transactions.csv`, adjusted to your machine.

`LOCAL` means the file is read by the Workbench client from the computer running Workbench. A path on the MySQL server is not necessarily a path visible to your Workbench client.

## Import safety and repeat runs

The schema script is safe to rerun and does not delete imported records. The import script also does not delete records, but it is an append operation; importing the same file again encounters the existing primary keys. For a fresh repeat of the full exercise, use a separate empty schema/database or deliberately clear the table only after confirming you have a backup and intend to remove its contents. No script here performs that deletion.

The scripts have not been executed against a MySQL server as part of this repository change. Run them in your own Workbench connection and check the results before relying on them.
