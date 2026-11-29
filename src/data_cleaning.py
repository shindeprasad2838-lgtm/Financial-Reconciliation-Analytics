from pathlib import Path
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
RAW = BASE / "data" / "raw"

po = pd.read_excel(RAW / "purchase_orders.xlsx")
inv = pd.read_excel(RAW / "invoices.xlsx")

print("Unique product names in POs:", po["product_name"].nunique())
print("Unique product names in invoices:", inv["product_name"].nunique())

not_in_po = sorted(set(inv["product_name"]) - set(po["product_name"]))
print("\nInvoice product names that do not exist in the PO table:")
for name in not_in_po:
    print(repr(name))

po["product_name"] = po["product_name"].str.strip().str.lower()
inv["product_name"] = inv["product_name"].str.strip().str.lower()

print("\n--- AFTER CLEANING ---")
print("Unique product names in POs:", po["product_name"].nunique())
print("Unique product names in invoices:", inv["product_name"].nunique())
print("Invoice names not in PO table:", set(inv["product_name"]) - set(po["product_name"]))

PROCESSED = BASE / "data" / "processed"
PROCESSED.mkdir(exist_ok=True)

po.to_csv(PROCESSED / "purchase_orders_clean.csv", index=False)
inv.to_csv(PROCESSED / "invoices_clean.csv", index=False)

print("\nSaved cleaned files to:", PROCESSED)