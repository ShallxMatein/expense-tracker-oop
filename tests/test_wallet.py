import unittest
from models.transaction import Income, Expense
from models.wallet import Wallet


class TestWallet(unittest.TestCase):
    def setUp(self):
        self.wallet = Wallet("Ifhul")

    def test_initial_balance_is_zero(self):
        self.assertEqual(self.wallet.get_balance(), 0.0)

    def test_add_income_and_expense_balance(self):
        self.wallet.add_transaction(Income(100000, "Gaji", "Gaji bulanan"))
        self.wallet.add_transaction(Expense(17000, "Makanan", "Warmindo"))

        self.assertEqual(self.wallet.get_total_income(), 100000.0)
        self.assertEqual(self.wallet.get_total_expense(), 17000.0)
        self.assertEqual(self.wallet.get_balance(), 83000.0)

    def test_invalid_transaction_amount_raises_error(self):
        with self.assertRaises(ValueError):
            Expense(-5000, "Makanan", "Nominal negatif")

        with self.assertRaises(ValueError):
            Income(0, "Bonus", "Nominal nol")

    def test_filter_by_category(self):
        self.wallet.add_transaction(Expense(17000, "makanan", "Warmindo"))
        self.wallet.add_transaction(Expense(16000, "Makanan", "Gado-Gado"))
        self.wallet.add_transaction(Expense(10000, "Transport", "Bensin"))

        hasil = self.wallet.filter_by_category("MAKANAN")
        self.assertEqual(len(hasil), 2)

    def test_remove_transaction(self):
        self.wallet.add_transaction(Income(50000, "Bonus", "Bonus proyek"))
        self.wallet.add_transaction(Expense(20000, "Transport", "Ojek online"))

        terhapus = self.wallet.remove_transaction(0)
        self.assertTrue(terhapus)
        self.assertEqual(len(self.wallet.transactions), 1)
        self.assertEqual(self.wallet.get_balance(), -20000.0)

    def test_expense_percentage_summary(self):
        self.wallet.add_transaction(Expense(25000, "Transport", "Bensin"))
        self.wallet.add_transaction(Expense(75000, "Makan", "Makan malam"))

        summary = self.wallet.get_expense_percentage()
        
        self.assertEqual(summary[0][0], "Makan")
        self.assertAlmostEqual(summary[0][2], 75.0)

        self.assertEqual(summary[1][0], "Transport")
        self.assertAlmostEqual(summary[1][2], 25.0)


if __name__ == "__main__":
    unittest.main()