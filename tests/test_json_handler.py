import os
import unittest
from models.transaction import Income, Expense
from storage.json_handler import JSONHandler

class TestJSONHandler(unittest.TestCase):
    def setUp(self):
        self.test_filepath = "data/test_temp_transactions.json"
        self.handler = JSONHandler(self.test_filepath)

    def tearDown(self):
        if os.path.exists(self.test_filepath):
            os.remove(self.test_filepath)

    def test_load_non_existent(self):
        hasil = self.handler.load_transactions()
        self.assertEqual(hasil, [])

    def test_save_and_load_transactions(self):
        data_asli = [
            Income(500000, "Gaji", "Gaji bulanan"),
            Expense(10000, "Minuman", "Kopi")
        ]
        self.handler.save_transactions(data_asli)
        hasil_muat = self.handler.load_transactions()

        self.assertEqual(len(hasil_muat), 2)
        self.assertIsInstance(hasil_muat[0], Income)
        self.assertIsInstance(hasil_muat[1], Expense)
        self.assertEqual(hasil_muat[0].amount, 500000)
        self.assertEqual(hasil_muat[1].amount, 10000)
        self.assertEqual(hasil_muat[0].date, data_asli[0].date)

    def test_overwrite_updated_transactions(self):
        data_awal = [
            Income(1000000, "Bulanan", "Bulanan"),
            Expense(10000, "Minuman", "Cappucino")
        ]
        self.handler.save_transactions(data_awal)
        self.handler.save_transactions([data_awal[0]])
        hasil_muat = self.handler.load_transactions()
        self.assertEqual(len(hasil_muat), 1)
        self.assertEqual(hasil_muat[0].category, "Bulanan")

    def test_corrupted_json_file(self):
        with open(self.test_filepath, mode="w", encoding="utf-8") as file:
            file.write("{ini bukan format json yang valid!")

        hasil_muat = self.handler.load_transactions()
        self.assertEqual(hasil_muat, [])

if __name__ == "__main__":
    unittest.main()