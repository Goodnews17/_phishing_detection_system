import pandas as pd

def clean_dataset(df):
    # Standard cleaning: drop duplicates and handle missing labels
    df = df.dropna(subset=['label'])
    df = df.drop_duplicates()
    return df
