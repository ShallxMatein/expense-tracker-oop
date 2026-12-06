from models.transaction import Income, Expense
from models.wallet import Wallet
from storage.json_handler import JSONHandler
from storage.csv_exporter import CSVExporter

storage = JSONHandler("data/transactions.json")
wallet = Wallet("Ifhul")
saved_transactions = storage.load_transactions()
csv_exporter = CSVExporter()

for i in saved_transactions:
    wallet.add_transaction(i)

while True:
    print("\n--- Selamat datang di project OOP keuangan Shallx ---")
    print("\n1. Tambah Pemasukan (Income)")
    print("2. Tambah Pengeluaran (Expense)")
    print("3. Menampilkan semua kategori")
    print("4. Lihat Ringkasan Saldo")
    print("5. Lihat Semua Riwayat Transaksi")
    print("6. Filter Transakasi Berdasarkan Kategori")
    print("7. Hapus transaksi")
    print("8. Lihat presentasi pengeluaran (berdasarkan kategori)")
    print("9. Filter berdasarkan tahun dan bulan")
    print("10. Export laporan ke CSV")
    print("11. Keluar")
    
    try:
        pilihan = int(input("\nMasukkan Pilihan: "))
    except:
        print("Input yang anda masukkan tidak valid!")
        continue

    if pilihan == 1:
        try:
            amount = float(input("\nMasukkan nominal pemasukan: "))
            category = input("Masukkan kategori (misal: Gaji, Bonus): ").capitalize()
            description = input("Masukkan keterangan: ")
            transaksi_baru = Income(amount, category, description)
            wallet.add_transaction(transaksi_baru)
            storage.save_transactions(wallet.transactions)
            print("Pemasukkan berhasil dicatat dan disimpan!")
        except:
            print("Input yang anda masukkan tidak valid!")
            continue
    elif pilihan == 2:
        try:
            uang_sekarang = wallet.get_balance()
            amount = float(input("\nMasukkan nominal pengeluaran: "))
            if amount > uang_sekarang:
                raise ValueError
            category = input("Masukkan kategori (misal: Makanan, Jajan): ").capitalize()
            description = input("Masukkan keterangan: ")
            transaksi_baru = Expense(amount, category, description)
            wallet.add_transaction(transaksi_baru)
            storage.save_transactions(wallet.transactions)
            print("Pengeluaran berhasil dicatat dan disimpan!")
        except:
            print("Anda harus memasukkan nominal, dan tidak boleh melebihi saldo anda sekarang")
    elif pilihan == 3:
        print("\n--- Berikut adalah semua kategori yang ada ---")
        for a, b in enumerate(wallet.get_category(), start=1):
            print(f"{a}. {b}")
    elif pilihan == 4:
        print("\n--- Ringkasan saldo anda ---")
        print(f"Total income anda adalah : {wallet.get_total_income():,.0f}")
        print(f"Total expense anda adalah : {wallet.get_total_expense():,.0f}")
        print(f"Sisa uang anda adalah : {wallet.get_balance():,.0f}")
    elif pilihan == 5:
        print("\n--- Daftar semua transaksi ---")
        daftar_transaksi = wallet.transactions

        if not daftar_transaksi:
            print("\nBelum ada riwayat transaksi!")
        else:
            print()
            for a, b in enumerate(daftar_transaksi, start=1):
                tipe = b.__class__.__name__
                print(f"{a}. [{b.date}] ({tipe}) {b.category} - Rp{b.amount:,.0f} | {b.description}")
    elif pilihan == 6:
        cari = input("\nMasukkan kategori yang ingin dicari: ")
        hasil = wallet.filter_by_category(cari)
        
        if not hasil:
            print("Tidak ada transaksi pada kategori tersebut.")
        else:
            for i in hasil:
                print(f"[{i.date}] {i.category} - Rp{i.amount:,.0f} ({i.description})")
    elif pilihan == 7:
        daftar_transaksi = wallet.transactions
        if not daftar_transaksi:
            print("\nBelum ada riwayat transaksi!")
        else:
            print("\n--- Daftar semua transaksi ---")
            print()
            for a, b in enumerate(daftar_transaksi, start=1):
                tipe = b.__class__.__name__
                print(f"{a}. [{b.date}] ({tipe}) {b.category} - Rp{b.amount:,.0f} | {b.description}")
        
        try:
            hapus = int(input("\nMasukkan nomor yang ingin dihapus: "))
        except:
            print("Input hanya harus berupa angka dari nomor transaksi yang ingin dihapus!")
            continue

        hasil = wallet.remove_transaction(hapus - 1)
        storage.save_transactions(wallet.transactions)
        if hasil:
            daftar_transaksi = wallet.transactions
            print("Transaksi berhasih di hapus")
            print("\n--- Daftar semua transaksi ---")
            print()
            for a, b in enumerate(daftar_transaksi, start=1):
                tipe = b.__class__.__name__
                print(f"{a}. [{b.date}] ({tipe}) {b.category} - Rp{b.amount:,.0f} | {b.description}")
        else:
            print("\nTranksaksi tidak berhasil dihapus, masukkan angka yang sesuai!")

    elif pilihan == 8:
        hasil = wallet.get_expense_percentage()
        print("\n--- Berikut adalah semua presentase dari pengeluaran kamu berdasarkan kategori---")
        for a, i in enumerate(hasil, start=1):
            print(f"{a}. {i[0]} | Total: Rp{i[1]} | Presentase: {i[2]:.1f}")
    elif pilihan == 9:
        try:
            tahun = int(input("\nMasukkan Tahun (contoh: 2026): "))
            bulan = int(input("Masukkan Bulan (1-12): "))
            if not (1 <= bulan <= 12):
                print("Bulan harus antara 1 sampai 12.")
                continue

            ringkasan = wallet.get_monthly_summary(tahun, bulan)
            daftar = ringkasan["transactions"]

            print(f"\nPeriode: {tahun:04d}-{bulan:02d} ({len(daftar)} transaksi)")
            print(f"Total Pemasukan  : Rp{ringkasan['income']:,.2f}")
            print(f"Total Pengeluaran: Rp{ringkasan['expense']:,.2f}")
            print(f"Selisih Bersih   : Rp{ringkasan['balance']:,.2f}")

            if not daftar:
                print("Tidak ada transaksi pada periode ini.")
            else:
                print("\n--- Berikut Adalah Riwayatnya ---")
                for idx, trx in enumerate(daftar, start=1):
                    print(f"{idx}. {trx}")
        except:
            print("Input tidak valid! Masukkan angka untuk tahun dan bulan.")
    elif pilihan == 10:
            print("\n--- EKSPOR LAPORAN KE CSV ---")
            print("1. Ekspor semua transaksi")
            print("2. Ekspor transaksi bulan tertentu")
            sub_pilihan = input("Pilih cakupan data (1/2): ").strip()

            try:
                if sub_pilihan == "1":
                    data_ekspor = wallet.transactions
                    nama_file = "semua_transaksi.csv"
                elif sub_pilihan == "2":
                    tahun = int(input("Masukkan Tahun (contoh: 2026): "))
                    bulan = int(input("Masukkan Bulan (1-12): "))
                    if not (1 <= bulan <= 12):
                        print("Bulan harus antara 1 sampai 12.")
                        continue
                    data_ekspor = wallet.filter_by_month(tahun, bulan)
                    nama_file = f"laporan_{tahun:04d}_{bulan:02d}.csv"
                else:
                    print("Pilihan tidak valid.")
                    continue

                hasil_path = csv_exporter.export_transactions(data_ekspor, nama_file)
                print(f"Berhasil! Laporan tersimpan di: {hasil_path}")

            except ValueError as e:
                print(f"Gagal mengekspor: {e}")
    elif pilihan == 11:
        print("\n--- Terimakasih telah menggunakan system ini! ---")
        break
    else:
        print("\nHanya tersedia pilihan 1-11")