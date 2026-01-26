import pandas as pd
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DATA_PATH = BASE_DIR / "data" / "ventas.csv"

df = pd.read_csv(DATA_PATH)

def count_nan_values(df):
    nan_count = df.isna().sum()
    return nan_count

def replace_nan(df):
    filled_df= df.fillna({'producto':"desconocido", 'cantidad':0})
    grouped_df= filled_df.groupby(["producto"], as_index=False)["cantidad"].sum()
    sorted_df= grouped_df.sort_values(by=["cantidad"], ascending=False)
    return sorted_df

print(replace_nan(df))