# Hands-on Sesi 1 — Modul A: Manajemen File (Project PyCharm)

Project latihan Sesi 1: merapikan script analisis penjualan kopi
(Kedai Kopi Senja, 12–25 Januari 2026) dari satu file berantakan
menjadi project Python yang terstruktur.

## Membuka project di PyCharm Community

1. Buka PyCharm, pilih **File > Open**.
2. Pilih folder project ini (`hands-on`).
3. PyCharm akan memakai interpreter dari `venv` project; kalau belum ada,
   buat lewat **File > Settings > Project > Python Interpreter > Add**,
   lalu install dependensi dari `requirements.txt`.

## Menjalankan program

- Buka `main.py`, klik kanan > **Run 'main'**, atau tekan tombol play ▶
  di pojok kanan atas editor.
- Pastikan working directory adalah folder project ini, supaya
  `penjualan_kopi.csv` ditemukan.
- Alternatif dari terminal: `python main.py`

## Struktur folder

```
hands-on/
├── main.py                 # titik masuk program (hasil refactor)
├── analisis_kopi.py        # script awal yang berantakan (titik awal)
├── penjualan_kopi.csv      # data penjualan 14 hari
├── requirements.txt        # dependensi (pandas)
├── README.md
└── kopi/                   # package hasil refactor
    ├── __init__.py
    ├── load.py             # baca_data(): baca CSV
    ├── clean.py            # seragamkan_tanggal(), hitung_pendapatan()
    └── summary.py          # ringkasan(), cetak_laporan()
```

## Catatan

- `analisis_kopi.py` adalah **titik awal yang berantakan**: semua logika
  di satu file, variabel `a`, `b`, `df2`, angka ajaib `25000` dan `0.11`
  tersebar, dan logika pembersihan tanggal disalin dua kali.
- `main.py` + package `kopi/` adalah **hasil refactor** dari script
  tersebut: fungsi kecil per modul, konstanta bernama
  (`HARGA_CANGKIR`, `PAJAK`), dan satu sumber kebenaran per logika.
- Refactor tidak mengubah hasil: output `python analisis_kopi.py`
  dan `python main.py` harus identik.
