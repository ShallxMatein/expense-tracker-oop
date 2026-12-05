from models.transaction import Transaction, Income, Expense

class Wallet:
    def __init__(self, owner):
        self.owner = owner
        self._transactions = []

    @property
    def transactions(self):
        return list(self._transactions)

    def add_transaction(self, transaction: Transaction):
        if not isinstance(transaction, Transaction):
            raise TypeError("Data harus berupa objek Income atau Expense")
        self._transactions.append(transaction)

    def get_balance(self):
        total = 0.0
        for i in self._transactions:
            total += i.get_impact()
        return total

    def get_total_income(self):
        total = 0.0
        for i in self._transactions:
            if isinstance(i, Income):
                total += i.amount
        return total

    def get_total_expense(self):
        total = 0.0
        for i in self._transactions:
            if isinstance(i, Expense):
                total += i.amount
        return total

    def filter_by_category(self, category):
        hasil = []
        for i in self._transactions:
            if i.category.lower() == category.lower():
                hasil.append(i)
        return hasil

    def remove_transaction(self, index):
        berubah = False
        for angka, item in enumerate(self._transactions):
            if angka == index:
                self._transactions.remove(item)
                berubah = True
                break
        return berubah

    def get_category(self):
        hasil = []
        for i in self.transactions:
            hasil.append(i.category)

        return set(hasil)

    def get_expense_percentage(self):
        hasil = []
        total_expense = self.get_total_expense()
        if total_expense == 0:
            return hasil

        category_totals = {}
        for i in self._transactions:
            if isinstance(i, Expense):
                kategori = i.category.strip()
                if kategori in category_totals:
                    category_totals[kategori] += i.amount
                else:
                    category_totals[kategori] = i.amount

        sorted_categories = sorted(category_totals.items(), key=lambda item: item[1], reverse=True)
        for key, value in sorted_categories:
            perhitungan = (value / total_expense) * 100
            hasil.append((key, value, perhitungan))
        
        return hasil

    def filter_by_year_and_month(self, year, month):
        prefix = f"{year:04d}-{month:02d}"
        return [t for t in self._transactions if t.date.startswith(prefix)]

    def get_monthly_summary(self, year: int, month: int) -> dict:
        transaksi_bulan_ini = self.filter_by_year_and_month(year, month)

        total_income = sum(
            t.amount for t in transaksi_bulan_ini if t.get_impact() > 0
        )
        total_expense = sum(
            t.amount for t in transaksi_bulan_ini if t.get_impact() < 0
        )

        return {
            "transactions": transaksi_bulan_ini,
            "income": float(total_income),
            "expense": float(total_expense),
            "balance": float(total_income - total_expense),
        }