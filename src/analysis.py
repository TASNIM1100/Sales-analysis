"""
Analysis helper functions for the sales analytics project.
"""

import pandas as pd


def get_summary_stats(dataframe: pd.DataFrame) -> pd.DataFrame:
    """
    Return summary statistics for numeric columns.
    """
    summary_statistics = dataframe.describe(include="all")
    return summary_statistics


def get_grouped_data(
    dataframe: pd.DataFrame, group_column: str, value_column: str
) -> pd.DataFrame:
    """
    Group data by one column and aggregate (sum) another column.
    """
    grouped_dataframe = (
        dataframe.groupby(group_column, as_index=False)[value_column].sum()
    )
    return grouped_dataframe


def get_top_categories(
    dataframe: pd.DataFrame,
    category_column: str = "category",
    value_column: str = "sales",
    top_n: int = 5,
) -> pd.DataFrame:
    """
    Return top categories by total value (for example, total sales).
    """
    top_categories = (
        dataframe.groupby(category_column, as_index=False)[value_column]
        .sum()
        .sort_values(by=value_column, ascending=False)
        .head(top_n)
    )
    return top_categories


def get_monthly_sales(dataframe: pd.DataFrame) -> pd.DataFrame:
    """
    Create monthly sales totals from the order_date column.
    """
    # Copy to avoid accidental modification of original data
    monthly_dataframe = dataframe.copy()

    # Ensure order_date is datetime
    monthly_dataframe["order_date"] = pd.to_datetime(
        monthly_dataframe["order_date"], errors="coerce"
    )

    # Create a month column in YYYY-MM format for grouping
    monthly_dataframe["order_month"] = monthly_dataframe["order_date"].dt.to_period("M")

    # Group by month and sum sales
    monthly_sales = (
        monthly_dataframe.groupby("order_month", as_index=False)["sales"].sum()
    )
    monthly_sales["order_month"] = monthly_sales["order_month"].astype(str)

    return monthly_sales
