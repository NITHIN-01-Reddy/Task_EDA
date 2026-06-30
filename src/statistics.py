import pandas as pd

def dataset_overview(df):
    print("=" * 60)
    print("DATASET OVERVIEW")
    print("=" * 60)

    print("\nFirst 5 Rows:")
    print(df.head())

    print("\nDataset Shape:")
    print(df.shape)

    print("\nColumn Names:")
    print(df.columns.tolist())

    print("\nData Types:")
    print(df.dtypes)


def summary_statistics(df):
    print("\n" + "=" * 60)
    print("SUMMARY STATISTICS")
    print("=" * 60)

    print(df.describe())


def missing_values(df):
    print("\n" + "=" * 60)
    print("MISSING VALUES")
    print("=" * 60)

    print(df.isnull().sum())


def unique_values(df):
    print("\n" + "=" * 60)
    print("UNIQUE VALUES")
    print("=" * 60)

    for column in df.columns:
        print(f"{column}: {df[column].nunique()} unique values")