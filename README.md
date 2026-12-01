# Financial Invoice and Purchase Order Reconciliation Analytics

An end-to-end analytics project that compares vendor invoices against purchase orders (POs) and flags discrepancies, using Python and MySQL. It is built on a simulated dataset and is inspired by invoice-to-PO reconciliation work I do as an analyst. It does not reproduce any proprietary platform.

## Business problem

A finance team receives invoices from many vendors. Before paying, it must check each invoice against the PO that authorised the purchase. Errors that go unnoticed can cause overpayment, double payment or payment to the wrong vendor. This project finds those problems automatically and reports them for review.

## Tools used

- Python (pandas, NumPy, SQLAlchemy) for exploration, cleaning and reconciliation
- MySQL for the database, joins, window functions and a reconciliation view
- Excel and Google Sheets for source data
- Git and GitHub for version control

## Dataset (simulated)

The data is simulated, with planted errors, so that the results can be tested.

| Table | Rows | Description |
| --- | --- | --- |
| vendors | 20 | Vendor details |
| purchase_orders | 500 | PO number, vendor, date, product, quantity, unit price, total |
| invoices | 490 | Invoice number, linked PO, vendor, date, product, quantity, unit price, total |

## Method

1. **Exploration** (`src/data_exploration.py`): checked shapes, data types, missing values and duplicates.
2. **Cleaning** (`src/data_cleaning.py`): product names had extra spaces and mixed capitalisation, so 25 distinct names appeared instead of 15. After trimming and lowercasing, both tables had 15. Raw files were not changed.
3. **Reconciliation** (`src/reconciliation.py`): joined each invoice to its PO with a left join, compared vendor, quantity, unit price and total, and checked duplicates and dates. Each invoice gets one status, using this priority: Missing PO, Duplicate Invoice, Vendor Mismatch, Quantity Mismatch, Price Mismatch, Invalid Date, Matched.
4. **MySQL** (`sql/`): loaded the cleaned data into MySQL (`src/load_to_mysql.py`), then rebuilt the same logic as a SQL view using `LEFT JOIN`, `CASE` and `ROW_NUMBER()`.
5. **Cross-check**: the Python and SQL results give the same counts.

## Results

| Status | Invoices |
| --- | --- |
| Matched | 315 |
| Price Mismatch | 40 |
| Quantity Mismatch | 40 |
| Duplicate Invoice | 30 |
| Vendor Mismatch | 25 |
| Missing PO | 25 |
| Invalid Date | 15 |
| **Total** | **490** |

## Key findings

- 175 of 490 invoices (about 36%) need review. This high rate comes from the planted errors in the simulated data.
- 30 duplicates: 15 are exact repeats of an invoice number, and 15 were resubmitted under a new invoice number. Checking only the invoice number would have missed the second group.
- 10 invoices have a different quantity and unit price but the same total amount, so a total-only check would have marked them as matched.
- 25 invoices have no usable PO: 10 have a blank PO number and 15 refer to a PO that does not exist.
- 15 invoices are dated before their PO.
- 65 POs have no invoice linked to them.

## Screenshots

![Status summary](docs/status_summary.png)
![Vendors with most exceptions](docs/vendor_exceptions.png)

## Project structure

```
data/raw         original Excel files
data/processed   cleaned data and reconciliation results
src              Python scripts
sql              MySQL scripts
reports          exceptions report
docs             screenshots
```

## How to run

1. Install the libraries: `pip install pandas openpyxl numpy sqlalchemy pymysql cryptography`
2. Run `src/data_exploration.py`, then `src/data_cleaning.py`, then `src/reconciliation.py`.
3. In MySQL, run `sql/database_creation.sql`.
4. Create `src/db_config.py` with your MySQL `USER`, `PASSWORD`, `HOST` and `DATABASE` values. This file is in `.gitignore` and is not uploaded.
5. Run `src/load_to_mysql.py`, then `sql/data_validation.sql` and `sql/reconciliation_queries.sql`.

## Author

Prasad Shinde