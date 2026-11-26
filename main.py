from kopi import cleaning, load, ringkasan

def main():
    df = load.baca_data("penjualan_kopi.csv")
    df_clean = cleaning.seragam_tanggal(df)
    df = ringkasan.hitung_pendapatan(df_clean)
    df = ringkasan.ringkasan(df)
    ringkasan.mencetak_laporan(df)

if __name__ == "__main__":
    main()