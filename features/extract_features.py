import pandas as pd

def get_numeric_features(df):
    features_to_exclude = ['URL', 'Domain', 'Title', 'TLD', 'label']
    numeric_cols = [col for col in df.columns if col not in features_to_exclude]
    return df[numeric_cols]
