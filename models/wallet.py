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