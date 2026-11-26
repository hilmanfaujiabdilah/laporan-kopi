HARGA_CANGKIR = 25_000
PAJAK = 0.11
BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]

def hitung_pendapatan(df):
    df["Pendapatan"] = df["Cangkir"] * HARGA_CANGKIR
    return df

def ringkasan(df):
    total_cangkir = int(df["Cangkir"].sum())
    pendapatan_kotor = int(df["Pendapatan"].sum())
    pajak = int(round(pendapatan_kotor * PAJAK))
    pendapatan_bersih = pendapatan_kotor - pajak
    total_hari = len(df)
    return {
        "total_cangkir": total_cangkir,
        "pendapatan_kotor": pendapatan_kotor,
        "pajak": pajak,
        "pendapatan_bersih": pendapatan_bersih,
        "total_hari": total_hari,
        "rata_cangkir": total_cangkir / total_hari,
        "rata_pendapatan": pendapatan_kotor / total_hari,
        "periode_awal": _format_tanggal(df["Tanggal"].min()),
        "periode_akhir": _format_tanggal(df["Tanggal"].max()),
    }

def _format_tanggal(tanggal):
    return f"{tanggal.day}, {BULAN[tanggal.month - 1]}, {tanggal.year}"

def _format_ribu(nilai):

    if float(nilai) == int(nilai):
        return f"{int(nilai):,}".replace(",", ".")

    return f"{nilai:,.1f}".replace(",", ".").replace(".", "X").replace("X", ".")

def mencetak_laporan(ringkasan):
    print("Laporan Penjualan Kopi")
    print("======================")
    print(f"Periode: {ringkasan["total_hari"]} hari ({ringkasan["periode_awal"]} - {ringkasan["periode_akhir"]} )")
    print(f"Total cangkir terjual: {_format_ribu(ringkasan["total_cangkir"])}")
    print(f"Pendapatan kotor: Rp. {_format_ribu(ringkasan["pendapatan_kotor"])}")
    print(f"Pajak (11%): Rp. {_format_ribu(ringkasan["pajak"])}")
    print(f"Pendapatan bersih: Rp. {_format_ribu(ringkasan["pendapatan_bersih"])}")
    print(f"Rata-rata cangkir per hari: {_format_ribu(ringkasan["rata_cangkir"])}")
    print(f"Rata-rata pendapatan per hari: Rp. {_format_ribu(ringkasan["rata_pendapatan"])}")