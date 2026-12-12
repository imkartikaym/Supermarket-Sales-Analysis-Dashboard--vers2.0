"""Data loading and cleaning for the Supermarket Sales Analysis project."""
from pathlib import Path
import pandas as pd

REQUIRED = [
    "Item Fat Content", "Item Identifier", "Item Type",
    "Outlet Establishment Year", "Outlet Identifier",
    "Outlet Location Type", "Outlet Size", "Outlet Type",
    "Item Visibility", "Item Weight", "Sales", "Rating"
]

def load_data(uploaded_file=None):
    if uploaded_file is not None:
        name = uploaded_file.name.lower()
        if name.endswith(".csv"):
            return pd.read_csv(uploaded_file)
        if name.endswith((".xlsx", ".xls")):
            return pd.read_excel(uploaded_file)
        raise ValueError("Please upload a CSV or Excel workbook.")
    path = Path(__file__).resolve().parents[1] / "data" / "Supermarket Sales Analysis Dashboard V2.xlsx"
    return pd.read_excel(path) if path.exists() else None

def clean_data(raw):
    df = raw.copy()
    df.columns = [str(c).strip() for c in df.columns]
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError("Missing required columns: " + ", ".join(missing))
    df["Item Fat Content"] = (
        df["Item Fat Content"].astype("string").str.strip().str.lower()
        .replace({"lf": "low fat", "low fat": "low fat", "reg": "regular"})
        .str.title()
    )
    for col in ["Outlet Establishment Year", "Item Visibility", "Item Weight", "Sales", "Rating"]:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    for col in ["Item Identifier", "Item Type", "Outlet Identifier", "Outlet Location Type", "Outlet Size", "Outlet Type"]:
        df[col] = df[col].astype("string").str.strip()
    return df

def quality_report(df):
    return {
        "records": int(len(df)),
        "duplicate_rows": int(df.duplicated().sum()),
        "missing_cells": int(df.isna().sum().sum()),
        "missing_item_weight": int(df["Item Weight"].isna().sum()),
        "unique_items": int(df["Item Identifier"].nunique()),
        "unique_outlets": int(df["Outlet Identifier"].nunique()),
        "fat_content_values_after_standardisation": sorted(df["Item Fat Content"].dropna().unique().tolist()),
    }
