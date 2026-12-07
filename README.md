# Expense Tracker CLI

![Python Unit Tests](https://github.com/ShallxMatein/expense-tracker-oop/actions/workflows/tests.yml/badge.svg)

Aplikasi pencatat keuangan pribadi berbasis Command Line Interface (CLI) yang dibangun menggunakan Python dengan pendekatan **Object-Oriented Programming (OOP)** modular, persistensi data JSON, pelaporan bulanan, ekspor laporan ke CSV, dan pengujian otomatis (`unittest`).

---

## Fitur Utama

- **Manajemen Transaksi Pemasukan & Pengeluaran:** Mencatat setiap transaksi lengkap dengan tanggal otomatis, kategori, nominal tervalidasi, dan deskripsi.
- **Ringkasan Saldo & Statistik Kategori:** Menghitung total pemasukan, total pengeluaran, saldo bersih, serta persentase pengeluaran per kategori yang diurutkan dari terbesar.
- **Filter Transaksi & Laporan Bulanan:** Menyaring riwayat transaksi berdasarkan kategori (*case-insensitive*) maupun periode tahun dan bulan tertentu (`YYYY-MM`).
- **Penyimpanan Persisten (JSON):** Menyimpan dan memuat ulang riwayat transaksi secara otomatis menggunakan serialisasi JSON yang tahan terhadap file hilang atau rusak.
- **Ekspor Laporan ke CSV:** Mengekspor seluruh transaksi atau transaksi pada bulan tertentu ke format `.csv` yang kompatibel dengan Microsoft Excel dan Google Sheets.
- **Automated Unit Testing & CI:** Dilengkapi suite pengujian unit (`unittest`) yang dijalankan otomatis melalui GitHub Actions pada setiap `push` dan `pull_request`.

---

## Arsitektur & Penerapan Konsep OOP

Proyek ini dirancang dengan memisahkan tanggung jawab (*Separation of Concerns*) ke dalam paket-paket terstruktur:

- **Encapsulation (`models/transaction.py`):** Atribut transaksi dilindungi dengan validasi pada constructor dan property untuk mencegah nominal nol atau negatif.
- **Inheritance & Polymorphism (`models/transaction.py`):** Class `Income` dan `Expense` mewarisi parent class `Transaction` serta meng-override method `get_impact()` untuk menentukan dampak positif atau negatif terhadap saldo.
- **Composition (`models/wallet.py`):** Class `Wallet` mengelola kumpulan objek `Transaction` dan menyediakan agregasi perhitungan saldo, persentase kategori, serta penyaringan bulanan.
- **Single Responsibility Principle (`storage/`):** `JSONHandler` khusus menangani serialisasi/deserialisasi disk, sedangkan `CSVExporter` khusus menangani pembuatan file laporan `.csv`.

---

## Struktur Proyek

```text
expense-tracker-oop/
├── .github/
│   └── workflows/
│       └── tests.yml             # Konfigurasi CI GitHub Actions untuk unit test
├── data/
│   └── transactions.json         # Penyimpanan data transaksi persisten
├── exports/                      # Direktori hasil ekspor file laporan .csv
├── models/
│   ├── __init__.py
│   ├── transaction.py            # Base class Transaction serta subclass Income & Expense
│   └── wallet.py                 # Class Wallet untuk manajemen & analisis transaksi
├── storage/
│   ├── __init__.py
│   ├── json_handler.py           # Penyimpanan dan pemuatan data format JSON
│   └── csv_exporter.py           # Ekspor laporan keuangan ke format CSV
├── tests/
│   ├── __init__.py
│   ├── test_wallet.py            # Pengujian logika bisnis Wallet & Transaction
│   ├── test_json_handler.py      # Pengujian persistensi & pemulihan JSON
│   └── test_csv_exporter.py      # Pengujian pembuatan file & validasi ekspor CSV
├── .gitignore
├── main.py                       # Entry point & antarmuka menu interaktif CLI
└── README.md
```

---

## Cara Menjalankan Aplikasi

1. **Pastikan Python 3.10+ sudah terpasang** di komputer Anda:
   ```bash
   python --version
   ```

2. **Clone repositori ini** ke komputer lokal Anda:
   ```bash
   git clone [https://github.com/ShallxMatein/expense-tracker-oop.git](https://github.com/ShallxMatein/expense-tracker-oop.git)
   cd expense-tracker-oop
   ```

3. **Jalankan program utama** dari folder akar proyek:
   ```bash
   python main.py
   ```

---

## Rencana Pengembangan Selanjutnya

* [x] Pemodelan OOP dasar (Transaction, Income, Expense, Wallet)
* [x] Menambahkan fitur hapus dan edit transaksi berdasarkan nomor urut.
* [x] Menambahkan ringkasan persentase pengeluaran terbesar per kategori.
* [x] Menulis *unit test* menggunakan modul bawaan `unittest`.
* [x] Menambahkan fitur ekspor laporan keuangan ke format `.csv`.
* [x] Filter transaksi dan ringkasan laporan bulanan (YYYY-MM)
* [ ] Fitur batas anggaran bulanan per kategori (BudgetManager)
* [ ] Pencarian transaksi berdasarkan kata kunci dan edit data transaksi