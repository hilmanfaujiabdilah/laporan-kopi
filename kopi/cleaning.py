import pandas as pd
def seragam_tanggal(df):
    df["Tanggal"] = pd.to_datetime(df["Tanggal"], format="mixed")
    return df