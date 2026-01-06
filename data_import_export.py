import pandas as pd
import os

def import_data():
    base_dir = os.path.dirname(os.path.abspath(__file__))
    path = os.path.join(base_dir, "data.csv")
    df = pd.read_csv(path)
    print(df.head())
    print(df.info())
    return df

def export_data(df):
    df.to_csv("processed_data.csv", index=False)
    print("Processed data saved.")
