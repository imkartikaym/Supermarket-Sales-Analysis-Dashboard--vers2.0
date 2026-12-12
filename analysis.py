"""Reusable metrics and statistical analysis."""
import pandas as pd

def overall_metrics(df):
    sales = float(df["Sales"].sum())
    return {
        "total_sales": sales,
        "average_sales": float(df["Sales"].mean()),
        "average_visibility": float(df["Item Visibility"].mean()),
        "median_sales": float(df["Sales"].median()),
        "minimum_sales": float(df["Sales"].min()),
        "maximum_sales": float(df["Sales"].max()),
        "sales_std": float(df["Sales"].std()),
        "records": int(len(df)),
        "items": int(df["Item Identifier"].nunique()),
        "outlets": int(df["Outlet Identifier"].nunique()),
    }

def sales_by(df, dimension):
    return df.groupby(dimension, dropna=False, as_index=False).agg(
        Sales=("Sales", "sum"),
        Average_Sales=("Sales", "mean"),
        Records=("Sales", "size"),
        Average_Visibility=("Item Visibility", "mean"),
    ).sort_values("Sales", ascending=False)

def fat_content_by_outlet(df):
    return df.pivot_table(
        index="Outlet Type", columns="Item Fat Content",
        values="Sales", aggfunc="sum", fill_value=0
    ).reset_index()

def category_by_outlet(df):
    return df.pivot_table(
        index="Outlet Type", columns="Item Type",
        values="Sales", aggfunc="sum", fill_value=0
    ).reset_index()

def sales_outliers(df):
    q1 = float(df["Sales"].quantile(0.25))
    q3 = float(df["Sales"].quantile(0.75))
    iqr = q3 - q1
    low = q1 - 1.5 * iqr
    high = q3 + 1.5 * iqr
    result = df[(df["Sales"] < low) | (df["Sales"] > high)].copy()
    return result, {"q1": q1, "q3": q3, "iqr": iqr, "lower_bound": low, "upper_bound": high}

def visibility_sales_correlation(df):
    return float(df[["Item Visibility", "Sales"]].corr(method="pearson").iloc[0, 1])
