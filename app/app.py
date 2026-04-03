"""
Streamlit dashboard for the sales analytics project.

Run with:
streamlit run app/app.py
"""

import os
import sys

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import streamlit as st

# Add project root to Python path so we can import from src/
PROJECT_ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
if PROJECT_ROOT not in sys.path:
    sys.path.append(PROJECT_ROOT)

from src.analysis import get_monthly_sales, get_top_categories
from src.data_cleaning import clean_sales_data, load_data


# ---------------------------
# Page setup
# ---------------------------
st.set_page_config(page_title="Sales Analytics Dashboard", layout="wide")
st.title("Sales Analytics Dashboard")
st.write("Interactive dashboard to explore sales performance by region and category.")


# ---------------------------
# Load and clean data
# ---------------------------
@st.cache_data
def load_and_prepare_data(file_path: str) -> pd.DataFrame:
    """
    Load raw data and apply cleaning functions.
    Streamlit caches this function so the app is faster on reruns.
    """
    raw_dataframe = load_data(file_path)
    cleaned_dataframe = clean_sales_data(raw_dataframe)
    return cleaned_dataframe


DATA_PATH = os.path.join(PROJECT_ROOT, "data", "raw_dataset.csv")

if not os.path.exists(DATA_PATH):
    st.error(
        "Dataset file not found. Please add your CSV file at: data/raw_dataset.csv"
    )
    st.stop()

sales_dataframe = load_and_prepare_data(DATA_PATH)


# ---------------------------
# Sidebar filters
# ---------------------------
st.sidebar.header("Filters")

# Filter 1: Region selection
available_regions = sorted(sales_dataframe["region"].dropna().unique().tolist())
selected_regions = st.sidebar.multiselect(
    "Select Region(s)", options=available_regions, default=available_regions
)

# Filter 2: Category selection
available_categories = sorted(sales_dataframe["category"].dropna().unique().tolist())
selected_categories = st.sidebar.multiselect(
    "Select Category(ies)", options=available_categories, default=available_categories
)

# Apply selected filters
filtered_dataframe = sales_dataframe[
    sales_dataframe["region"].isin(selected_regions)
    & sales_dataframe["category"].isin(selected_categories)
].copy()

if filtered_dataframe.empty:
    st.warning("No data matches your filters. Please adjust the sidebar selections.")
    st.stop()


# ---------------------------
# KPI cards
# ---------------------------
total_sales = filtered_dataframe["sales"].sum()
total_profit = filtered_dataframe["profit"].sum()
total_orders = filtered_dataframe["order_id"].nunique()
average_discount = filtered_dataframe["discount"].mean()

kpi_col1, kpi_col2, kpi_col3, kpi_col4 = st.columns(4)
kpi_col1.metric("Total Sales", f"${total_sales:,.2f}")
kpi_col2.metric("Total Profit", f"${total_profit:,.2f}")
kpi_col3.metric("Total Orders", f"{total_orders:,}")
kpi_col4.metric("Average Discount", f"{average_discount:.2%}")

st.markdown("---")


# ---------------------------
# Interactive chart 1: Monthly sales trend
# ---------------------------
st.subheader("Monthly Sales Trend")
monthly_sales_dataframe = get_monthly_sales(filtered_dataframe)

fig_line, ax_line = plt.subplots(figsize=(10, 4))
sns.lineplot(
    data=monthly_sales_dataframe,
    x="order_month",
    y="sales",
    marker="o",
    ax=ax_line,
)
ax_line.set_title("Sales Trend by Month")
ax_line.set_xlabel("Order Month")
ax_line.set_ylabel("Total Sales")
ax_line.tick_params(axis="x", rotation=45)
st.pyplot(fig_line)


# ---------------------------
# Interactive chart 2: Top categories
# ---------------------------
st.subheader("Top Categories by Sales")
top_categories_dataframe = get_top_categories(
    filtered_dataframe, category_column="category", value_column="sales", top_n=10
)

fig_bar, ax_bar = plt.subplots(figsize=(8, 4))
sns.barplot(
    data=top_categories_dataframe,
    x="sales",
    y="category",
    palette="Blues_d",
    ax=ax_bar,
)
ax_bar.set_title("Top Categories by Total Sales")
ax_bar.set_xlabel("Total Sales")
ax_bar.set_ylabel("Category")
st.pyplot(fig_bar)


# ---------------------------
# Optional data preview
# ---------------------------
with st.expander("Show filtered data table"):
    st.dataframe(filtered_dataframe.head(50))
