### Struktur Folder Proyek

```text
expense-tracker-oop/
├── models/
│   ├── __init__.py
│   ├── transaction.py    # Class Transaction, Income, Expense
│   └── wallet.py         # Class Wallet untuk mengelola daftar transaksi
├── storage/
│   ├── __init__.py
│   └── json_handler.py   # Class untuk baca/tulis data ke file JSON
├── data/
│   └── transactions.json # File penyimpanan data (dibuat otomatis)
├── main.py               # Entry point & menu interaktif CLI
└── README.md             # Dokumentasi cara menjalankan proyek
```