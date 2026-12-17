"""
Data Preprocessing Module

Project: Fault Detection in VLSI Circuits Using AI/ML

Purpose:
- Load VLSI fault detection dataset.
- Inspect missing values.
- Separate input features and target labels.
- Prepare data for machine learning.
"""

import pandas as pd


def load_dataset(file_path):
    """Load the CSV dataset."""
    try:
        data = pd.read_csv(file_path)
        print("Dataset loaded successfully!")
        print("Dataset Shape:", data.shape)
        return data

    except FileNotFoundError:
        print("Dataset file not found.")
        return None


def inspect_dataset(data):
    """Display basic dataset information."""
    if data is not None:
        print("\nFirst Five Records:")
        print(data.head())

        print("\nMissing Values:")
        print(data.isnull().sum())

        print("\nDataset Information:")
        print(data.info())


if __name__ == "__main__":
    dataset = load_dataset(
        "Dataset/fault_detection_dataset.csv"
    )

    inspect_dataset(dataset)
