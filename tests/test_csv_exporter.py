import csv
import os
import shutil
import unittest
from models.transaction import Income, Expense
from storage.csv_exporter import CSVExporter

class TestCSVExporter(unittest.TestCase):
    def setUp(self):
        self.test_dir = "test_exports_temp"
        self.exporter = CSVExporter(default_dir=self.test_dir)

    def tearDown(self):
        if os.path.exists(self.test_dir):
            shutil.rmtree(self.test_dir)

    def test_export_transactions_success(self):
        """Memastikan file CSV terbuat dengan header dan isi baris yang akurat."""
        transaksi = [
            Income(1000000, "Gaji", "Gaji bulanan"),
            Expense(25000, "Makan", "Nasi campur")
        ]
        filepath = self.exporter.export_transactions(transaksi, "uji_laporan.csv")

        self.assertTrue(os.path.exists(filepath))

        with open(filepath, mode="r", encoding="utf-8") as file:
            rows = list(csv.reader(file))

        self.assertEqual(len(rows), 3)  # 1 header + 2 baris transaksi
        self.assertEqual(rows[0], ["Tanggal", "Tipe", "Kategori", "Nominal", "Deskripsi"])
        self.assertEqual(rows[1][1], "Pemasukan")
        self.assertEqual(rows[1][2], "Gaji")
        self.assertEqual(rows[2][1], "Pengeluaran")
        self.assertEqual(rows[2][3], "25000")

    def test_export_empty_transactions_raises_error(self):
        """Memastikan ekspor daftar transaksi kosong memunculkan ValueError."""
        with self.assertRaises(ValueError):
            self.exporter.export_transactions([], "kosong.csv")

if __name__ == "__main__":
    unittest.main()