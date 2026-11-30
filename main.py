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
        pilihan = int(input("\nMasukkan Pilihan: "))
    except:
        print("Anda hanya bisa memasukkan input 1-6")
        continue

    if pilihan == 1:
        try:
            amount = float(input("\nMasukkan nominal pemasukan: "))
            category = input("Masukkan kategori (misal: Gaji, Bonus): ")
            description = input("Masukkan keterangan: ")
            transaksi_baru = Income(amount, category, description)
            wallet.add_transaction(transaksi_baru)
            storage.save_transactions(wallet._transactions)
            print("Pemasukkan berhasil dicatat dan disimpan!")
        except:
            print("Input yang anda masukkan tidak valid!")
            continue
    elif pilihan == 2:
        try:
            amount = float(input("\nMasukkan nominal pemasukan: "))
            category = input("Masukkan kategori (misal: Makanan, Jajan): ")
            description = input("Masukkan keterangan: ")
            transaksi_baru = Expense(amount, category, description)
            wallet.add_transaction(transaksi_baru)
            storage.save_transactions(wallet._transactions)
            print("Pengeluaran berhasil dicatat dan disimpan!")
        except:
            print("Input yang anda masukkan tidak valid!")
    elif pilihan == 3:
        print(f"\nTotal income anda adalah : {wallet.get_total_income()}")
        print(f"\nTotal expense anda adalah : {wallet.get_total_expense()}")
        print(f"\nSisa uang anda adalah : {wallet.get_balance()}")