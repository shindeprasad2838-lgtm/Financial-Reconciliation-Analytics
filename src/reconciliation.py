from pathlib import Path
import pandas as pd
import numpy as np

BASE = Path(__file__).resolve().parent.parent
PROCESSED = BASE / "data" / "processed"

po = pd.read_csv(PROCESSED / "purchase_orders_clean.csv")
inv = pd.read_csv(PROCESSED / "invoices_clean.csv")

merged = inv.merge(po, on="po_id", how="left", suffixes=("_inv", "_po"), indicator=True)

print("Merged shape:", merged.shape)
print(merged["_merge"].value_counts())

merged["vendor_match"] = merged["vendor_id_inv"] == merged["vendor_id_po"]
merged["quantity_match"] = merged["quantity_inv"] == merged["quantity_po"]
merged["price_match"] = merged["unit_price_inv"] == merged["unit_price_po"]
merged["amount_match"] = merged["total_amount_inv"] == merged["total_amount_po"]

has_po = merged["_merge"] == "both"

print("\n--- MISMATCHES (invoices that have a PO) ---")
for col in ["vendor_match", "quantity_match", "price_match", "amount_match"]:
    print(col, "-> mismatches:", (~merged.loc[has_po, col]).sum())

conditions = [
    ~has_po,
    ~merged["vendor_match"],
    ~merged["quantity_match"],
    ~merged["price_match"],
]
labels = ["Missing PO", "Vendor Mismatch", "Quantity Mismatch", "Price Mismatch"]

merged["reconciliation_status"] = np.select(conditions, labels, default="Matched")
merged["discrepancy_amount"] = merged["total_amount_inv"] - merged["total_amount_po"]

print("\n--- RECONCILIATION STATUS ---")
print(merged["reconciliation_status"].value_counts())

merged["invoice_date"] = pd.to_datetime(merged["invoice_date"])
merged["po_date"] = pd.to_datetime(merged["po_date"])

merged["is_duplicate"] = merged.duplicated(
    subset=["po_id", "vendor_id_inv", "quantity_inv", "unit_price_inv"], keep="first"
)
merged["date_invalid"] = merged["invoice_date"] < merged["po_date"]

print("\n--- ADDITIONAL CHECKS ---")
print("Duplicate invoices:", merged["is_duplicate"].sum())
print("Invoices dated before their PO:", merged["date_invalid"].sum())

final_conditions = [
    ~has_po,
    merged["is_duplicate"],
    ~merged["vendor_match"],
    ~merged["quantity_match"],
    ~merged["price_match"],
    merged["date_invalid"],
]
final_labels = [
    "Missing PO",
    "Duplicate Invoice",
    "Vendor Mismatch",
    "Quantity Mismatch",
    "Price Mismatch",
    "Invalid Date",
]

merged["final_status"] = np.select(final_conditions, final_labels, default="Matched")

print("\n--- FINAL STATUS ---")
print(merged["final_status"].value_counts())

REPORTS = BASE / "reports"
REPORTS.mkdir(exist_ok=True)

merged.to_csv(PROCESSED / "reconciliation_results.csv", index=False)

exceptions = merged[merged["final_status"] != "Matched"]
exceptions.to_csv(REPORTS / "exceptions_report.csv", index=False)

print("\nSaved results:", len(merged), "rows")
print("Saved exceptions:", len(exceptions), "rows")