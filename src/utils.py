"""
Reusable utility functions for the DataLab competition.
"""

import pandas as pd


def load_csv(file_path):
    """
    Load a CSV dataset.

    Args:
        file_path (str): Path to the CSV file.

    Returns:
        pd.DataFrame: Loaded dataset.
    """
    return pd.read_csv(file_path)


def dataset_overview(df):
    """
    Display basic information about a dataset.
    """
    print("Dataset shape:", df.shape)
    print("\nData types:")
    print(df.dtypes)
    print("\nMissing values:")
    print(df.isnull().sum())
    print("\nDuplicate rows:", df.duplicated().sum())
