import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import streamlit as st
import plotly.express as px
import plotly.graph_objects as go
from src.data_cleaning import load_data, clean_data, quality_report
from src.analysis import overall_metrics, sales_by, fat_content_by_outlet, category_by_outlet, sales_outliers, visibility_sales_correlation

st.set_page_config(page_title="Supermarket Sales Analysis | SapphireIQ", page_icon="🛒", layout="wide")
st.title("Supermarket Sales Analysis Dashboard")
st.caption("SapphireIQ | Product • Outlet • Sales • Statistical Insights")

with st.sidebar:
    st.header("Dataset")
    uploaded = st.file_uploader("Upload Excel or CSV", type=["xlsx", "xls", "csv"])
    st.divider()
    st.header("Filters")

try:
    raw = load_data(uploaded)
    if raw is None:
        st.info("Upload the V2 supermarket dataset to view the dashboard.")
        st.stop()
    df = clean_data(raw)
except Exception as exc:
    st.error(f"Could not load the dataset: {exc}")
    st.stop()

filtered = df.copy()
with st.sidebar:
    for col, label in [
        ("Item Type", "Product category"),
        ("Item Fat Content", "Fat content"),
        ("Outlet Type", "Outlet type"),
        ("Outlet Location Type", "Outlet location tier"),
        ("Outlet Size", "Outlet size"),
        ("Outlet Identifier", "Outlet"),
    ]:
        opts = sorted(filtered[col].dropna().astype(str).unique())
        selected = st.multiselect(label, opts, default=opts)
        filtered = filtered[filtered[col].astype(str).isin(selected)]

m = overall_metrics(filtered)
st.subheader("1. Overall Sales Performance")
k = st.columns(5)
k[0].metric("Total Sales", f'{m["total_sales"]:,.2f}')
k[1].metric("Average Sales / Record", f'{m["average_sales"]:,.2f}')
k[2].metric("Average Visibility", f'{m["average_visibility"]:.4f}')
k[3].metric("Median Sales", f'{m["median_sales"]:,.2f}')
k[4].metric("Records", f'{m["records"]:,}')

left, right = st.columns(2)
with left:
    cat = sales_by(filtered, "Item Type")
    st.plotly_chart(px.bar(cat, x="Item Type", y="Sales", title="Sales by Product Category"),
                    use_container_width=True)
with right:
    outlet = sales_by(filtered, "Outlet Type")
    st.plotly_chart(px.bar(outlet, x="Outlet Type", y="Sales", title="Sales by Outlet Type"),
                    use_container_width=True)

st.divider()
st.subheader("2. Product Category & Sales Comparison")
all_cat = filtered.groupby("Item Type")["Sales"].sum().sort_values(ascending=False)
top4_share = (all_cat.head(4).sum() / all_cat.sum() * 100) if all_cat.sum() else 0
c1, c2 = st.columns(2)
with c1:
    st.metric("Top 4 Categories' Share of Sales", f"{top4_share:.2f}%")
    st.plotly_chart(px.pie(all_cat.head(4).rename_axis("Item Type").reset_index(name="Sales"),
                           names="Item Type", values="Sales", title="Top 4 Category Sales Mix"),
                    use_container_width=True)
with c2:
    st.plotly_chart(px.bar(cat.sort_values("Sales"), x="Sales", y="Item Type",
                           orientation="h", title="Category Sales Ranking"),
                    use_container_width=True)
st.dataframe(cat, use_container_width=True, hide_index=True)

st.divider()
st.subheader("3. Outlet Performance & Sales Relationships")
fat = fat_content_by_outlet(filtered)
fat_long = filtered.groupby(["Outlet Type", "Item Fat Content"], as_index=False)["Sales"].sum()
c1, c2 = st.columns(2)
with c1:
    st.plotly_chart(px.bar(fat_long, x="Outlet Type", y="Sales", color="Item Fat Content",
                           barmode="group", title="Low Fat vs Regular Sales by Outlet"),
                    use_container_width=True)
with c2:
    st.plotly_chart(px.scatter(filtered, x="Item Visibility", y="Sales", color="Item Type",
                               hover_data=["Outlet Identifier", "Outlet Type"],
                               title="Product Visibility vs Sales"), use_container_width=True)
corr = visibility_sales_correlation(filtered) if len(filtered) > 1 else float("nan")
st.metric("Visibility–Sales Pearson Correlation", f"{corr:.4f}" if corr == corr else "Not available")
st.caption("Correlation is descriptive and does not prove that visibility causes sales changes.")

cat_outlet = filtered.pivot_table(index="Outlet Type", columns="Item Type",
                                  values="Sales", aggfunc="sum", fill_value=0).reset_index()
st.markdown("**Category sales contribution across outlet types**")
st.dataframe(cat_outlet, use_container_width=True, hide_index=True)

st.divider()
st.subheader("4. Statistical Analysis of Sales")
outliers, bounds = sales_outliers(filtered)
c = st.columns(5)
c[0].metric("Mean", f'{m["average_sales"]:.2f}')
c[1].metric("Median", f'{m["median_sales"]:.2f}')
c[2].metric("Minimum", f'{m["minimum_sales"]:.2f}')
c[3].metric("Maximum", f'{m["maximum_sales"]:.2f}')
c[4].metric("Standard Deviation", f'{m["sales_std"]:.2f}')
st.write(f"IQR method bounds: lower = {bounds['lower_bound']:.2f}; upper = {bounds['upper_bound']:.2f}.")
st.write(f"Unusually high/low sales records identified: **{len(outliers):,}**.")
if len(outliers):
    st.dataframe(outliers.drop(columns=[], errors="ignore").head(100), use_container_width=True, hide_index=True)
else:
    st.info("No sales records fall outside the 1.5 × IQR bounds for the current filters.")

st.markdown("**Average sales by product category**")
st.dataframe(filtered.groupby("Item Type", as_index=False).agg(
    Average_Sales=("Sales", "mean"), Median_Sales=("Sales", "median"),
    Minimum_Sales=("Sales", "min"), Maximum_Sales=("Sales", "max")
).sort_values("Average_Sales", ascending=False), use_container_width=True, hide_index=True)

st.markdown("**Average sales by outlet type and location tier**")
st.dataframe(filtered.groupby(["Outlet Type", "Outlet Location Type"], as_index=False).agg(
    Average_Sales=("Sales", "mean"), Total_Sales=("Sales", "sum"), Records=("Sales", "size")
), use_container_width=True, hide_index=True)

with st.expander("Data quality and dataset preview"):
    st.write(quality_report(df))
    st.write("Missing values by column", df.isna().sum().to_dict())
    st.dataframe(filtered.head(30), use_container_width=True, hide_index=True)

st.download_button("Download filtered dataset", filtered.to_csv(index=False).encode("utf-8"),
                   file_name="supermarket_sales_filtered.csv", mime="text/csv")
st.caption("SapphireIQ | Supermarket Sales Analysis Dashboard — Version 2")
