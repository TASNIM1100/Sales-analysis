"""
Data cleaning helper functions for the sales analytics project.

These functions are intentionally simple and heavily commented
so beginners can follow every step.
"""

import pandas as pd


def load_data(file_path: str) -> pd.DataFrame:
    """
    Load a CSV file into a pandas DataFrame.
    """
    # Read CSV file from the given path
    dataframe = pd.read_csv(file_path)
    return dataframe


def standardize_column_names(dataframe: pd.DataFrame) -> pd.DataFrame:
    """
    Clean column names to make them easier to work with:
    - Convert to lowercase
    - Remove spaces at the start/end
    - Replace inner spaces with underscores
    """
    # Make a copy so the original data is not modified directly
    cleaned_dataframe = dataframe.copy()

    # Standardize each column name
    cleaned_dataframe.columns = [
        column_name.strip().lower().replace(" ", "_")
        for column_name in cleaned_dataframe.columns
    ]
    return cleaned_dataframe


def handle_missing_values(dataframe: pd.DataFrame) -> pd.DataFrame:
    """
    Handle missing values using beginner-friendly logic:
    - Numeric columns: fill with median
    - Object/text columns: fill with 'Unknown'
    """
    # Copy data to avoid changing the original DataFrame directly
    cleaned_dataframe = dataframe.copy()

    # Loop through each column to apply simple missing-value rules
    for column_name in cleaned_dataframe.columns:
        if cleaned_dataframe[column_name].dtype == "object":
            cleaned_dataframe[column_name] = cleaned_dataframe[column_name].fillna(
                "Unknown"
            )
        else:
            median_value = cleaned_dataframe[column_name].median()
            cleaned_dataframe[column_name] = cleaned_dataframe[column_name].fillna(
                median_value
            )

    return cleaned_dataframe


def remove_duplicates(dataframe: pd.DataFrame) -> pd.DataFrame:
    """
    Remove duplicated rows from the DataFrame.
    """
    # Drop duplicated rows and keep the first occurrence
    cleaned_dataframe = dataframe.drop_duplicates().copy()
    return cleaned_dataframe


def convert_data_types(dataframe: pd.DataFrame) -> pd.DataFrame:
    """
    Convert common columns to proper data types when available.
    This function is written for a typical sales dataset.
    """
    cleaned_dataframe = dataframe.copy()

    # Convert date column to datetime if present
    if "order_date" in cleaned_dataframe.columns:
        cleaned_dataframe["order_date"] = pd.to_datetime(
            cleaned_dataframe["order_date"], errors="coerce"
        )

    # Convert numeric-like columns to numeric types if present
    numeric_columns = ["sales", "quantity", "discount", "profit"]
    for column_name in numeric_columns:
        if column_name in cleaned_dataframe.columns:
            cleaned_dataframe[column_name] = pd.to_numeric(
                cleaned_dataframe[column_name], errors="coerce"
            )

    return cleaned_dataframe


def clean_sales_data(dataframe: pd.DataFrame) -> pd.DataFrame:
    """
    Run the full cleaning pipeline in one function.
    """
    cleaned_dataframe = standardize_column_names(dataframe)
    cleaned_dataframe = handle_missing_values(cleaned_dataframe)
    cleaned_dataframe = remove_duplicates(cleaned_dataframe)
    cleaned_dataframe = convert_data_types(cleaned_dataframe)
    return cleaned_dataframe
