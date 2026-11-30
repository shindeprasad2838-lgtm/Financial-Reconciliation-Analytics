from pathlib import Path
import pandas as pd
from sqlalchemy import create_engine
from sqlalchemy.engine import URL
from db_config import USER, PASSWORD, HOST, DATABASE

BASE = Path(__file__).resolve().parent.parent
RAW = BASE / "data" / "raw"
PROCESSED = BASE / "data" / "processed"

url = URL.create("mysql+pymysql", username=USER, password=PASSWORD,
                 host=HOST, database=DATABASE)
engine = create_engine(url)

vendors = pd.read_excel(RAW / "vendors.xlsx")
po = pd.read_csv(PROCESSED / "purchase_orders_clean.csv", parse_dates=["po_date"])
inv = pd.read_csv(PROCESSED / "invoices_clean.csv", parse_dates=["invoice_date"])

vendors.to_sql("vendors", engine, if_exists="append", index=False)
po.to_sql("purchase_orders", engine, if_exists="append", index=False)
inv.to_sql("invoices", engine, if_exists="append", index=False)
print("Loaded.")