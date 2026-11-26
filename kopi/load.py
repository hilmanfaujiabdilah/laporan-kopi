import pandas as pd

def baca_data(path):
    """Membaca file CSV Penjualan kopi kembalikan Dataframe"""
    return pd.read_csv(path)