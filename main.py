from models.transaction import Income, Expense
from models.wallet import Wallet
from storage.json_handler import JSONHandler

storage = JSONHandler("data/transactions.json")
wallet = Wallet("Ifhul")
saved_transactions = storage.load_transactions()

for i in saved_transactions:
    wallet.add_transaction(i)

while True:
    print("\n1. Tambah Pemasukan (Income)")
    print("2. Tambah Pengeluaran (Expense)")
    print("3. Lihat Ringkasan Saldo")
    print("4. Lihat Semua Riwayat Transaksi")
    print("5. Filter Transakasi Berdasarkan Kategori")
    print("6. Keluar")
    
    try:
        pilihan = int(input("Masukkan Pilihan: "))
    except:
        print("Anda hanya bisa memasukkan input 1-6")
        continue

    if pilihan == 1:
        try:
            amount = float(input("Masukkan Amount: "))
            category = input("Masukkan Category: ")
            description = input("Masukkan Description: ")
        except:
            print("Input yang anda masukkan tidak valid")
            continue