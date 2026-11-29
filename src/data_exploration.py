from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
RAW = BASE / "data" / "raw"

po = pd.read_excel(RAW / "purchase_orders.xlsx")
inv = pd.read_excel(RAW / "invoices.xlsx")
vendors = pd.read_excel(RAW / "vendors.xlsx")

print("Purchase orders:", po.shape)
print("Invoices:", inv.shape)
print("Vendors:", vendors.shape)
pd.set_option("display.width", 200)
pd.set_option("display.max_columns", None)

print("\n--- PURCHASE ORDERS (first 5 rows) ---")
print(po.head())

print("\n--- INVOICES (first 5 rows) ---")
print(inv.head())

print("\n--- VENDORS (first 5 rows) ---")
print(vendors.head())
for name, df in [("PURCHASE ORDERS", po), ("INVOICES", inv), ("VENDORS", vendors)]:
    print("\n" + "=" * 50)
    print(name)
    print("\nData types:")
    print(df.dtypes)
    print("\nMissing values per column:")
    print(df.isnull().sum())
print("\n" + "=" * 50)
print("DUPLICATE AND LINK CHECKS")

print("Fully duplicated invoice rows:", inv.duplicated().sum())
print("Repeated invoice_id values:", inv["invoice_id"].duplicated().sum())
print("Invoices with blank po_id:", inv["po_id"].isnull().sum())

valid_po = inv["po_id"].dropna()
print("Invoices whose po_id is not in the PO table:", (~valid_po.isin(po["po_id"])).sum())