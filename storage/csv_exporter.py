import csv
import os

class CSVExporter:
    def __init__(self, default_dir: str = "exports"):
        self.default_dir = default_dir

    def export_transactions(self, transactions: list, filename: str = "laporan_keuangan.csv") -> str:
        if not transactions:
            raise ValueError("Tidak ada data transaksi untuk diekspor.")

        os.makedirs(self.default_dir, exist_ok=True)
        filepath = os.path.join(self.default_dir, filename)

        headers = ["Tanggal", "Tipe", "Kategori", "Nominal", "Deskripsi"]

        with open(filepath, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)
            writer.writerow(headers)

            for trx in transactions:
                tipe = "Pemasukan" if trx.get_impact() > 0 else "Pengeluaran"
                writer.writerow([
                    trx.date,
                    tipe,
                    trx.category,
                    trx.amount,
                    trx.description
                ])

        return filepath