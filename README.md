# Expense Tracker CLI (OOP Python)

Aplikasi pencatat keuangan pribadi berbasis terminal (*Command Line Interface*) yang dibangun menggunakan bahasa pemrograman **Python** dengan pendekatan **Object-Oriented Programming (OOP)** dan penyimpanan data lokal berformat **JSON**.

Proyek ini dibuat untuk mempraktikkan perancangan kode modular yang rapi serta penerapan empat pilar utama OOP dalam kasus nyata.

---

## Fitur Utama

* **Pencatatan Pemasukan & Pengeluaran:** Mencatat transaksi masuk (`Income`) dan keluar (`Expense`) beserta nominal, kategori, deskripsi, dan stempel waktu otomatis.
* **Kalkulasi Saldo Otomatis:** Menghitung total pemasukan, total pengeluaran, dan sisa saldo bersih secara otomatis.
* **Filter Kategori:** Menyaring dan menampilkan riwayat transaksi berdasarkan kategori tertentu (tidak sensitif huruf besar/kecil).
* **Penyimpanan Permanen (JSON Persistence):** Riwayat transaksi otomatis disimpan ke file `data/transactions.json` dan dimuat kembali saat aplikasi dijalankan ulang.

---

## Penerapan Konsep OOP

* **Encapsulation:** Mengelola atribut transaksi dan daftar riwayat di dalam class dengan perlindungan akses menggunakan konvensi `_transactions` dan `@property`.
* **Inheritance:** Class `Income` dan `Expense` mewarisi struktur dasar serta validasi nominal dari class induk `Transaction`.
* **Polymorphism:** Method `get_impact()` di-*override* pada masing-masing subclass sehingga `Income` mengembalikan nilai positif dan `Expense` mengembalikan nilai negatif saat perhitungan saldo.
* **Composition:** Class `Wallet` menampung dan mengelola kumpulan objek `Transaction`.

---

## Struktur Folder Proyek

```text
expense-tracker-oop/
├── models/
│   ├── __init__.py
│   ├── transaction.py    # Class Transaction, Income, dan Expense
│   └── wallet.py         # Class Wallet untuk manajemen transaksi & saldo
├── storage/
│   ├── __init__.py
│   ├── json_handler.py   # Class JSONHandler untuk simpan & muat data JSON
│   └── csv_exporter.py      <-- File baru untuk ekspor CSV
├── data/
│   └── transactions.json # File penyimpanan data (otomatis dibuat saat aplikasi jalan)
├── tests/
│   ├── __init__.py
│   ├── test_wallet.py          # Menguji logika Transaction & Wallet
│   ├── test_json_handler.py    # Menguji proses baca/tulis storage JSONHandler
│   └── test_csv_exporter.py <-- Unit test baru untuk CSVExporter
├── main.py               # Entry point & menu interaktif CLI
├── .gitignore            # Daftar file/folder yang diabaikan Git
└── README.md             # Dokumentasi proyek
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

* [x] Menambahkan fitur hapus dan edit transaksi berdasarkan nomor urut.
* [x] Menambahkan ringkasan persentase pengeluaran terbesar per kategori.
* [x] Menulis *unit test* menggunakan modul bawaan `unittest`.
* [ ] Menambahkan fitur ekspor laporan keuangan ke format `.csv`.