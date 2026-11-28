from datetime import datetime

class Transaction:
    def __init__(self, amount, category, description, date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")):
        if amount <= 0:
            raise ValueError
        else:
            self.amount = amount
        self.category = category
        self.description = description
        self.date = date

    def get_impact(self):
        return 0.0

    def to_dict(self):
        return {
            "type": self.__class__.__name__,
            "amount": self.amount,
            "category": self.category,
            "description": self.description,
            "date": self.date
        }

class Income(Transaction):
    def get_impact(self):
        return self.amount

class Expense(Transaction):
    def get_impact(self):
        return -self.amount

if __name__ == "__main__":
    gaji = Income(5000000, "Gaji", "Gaji bulanan")
    makan = Expense(25000, "Makanan", "Nasi goreng")

    print(gaji.get_impact())   # Harus mencetak: 5000000
    print(makan.get_impact())  # Harus mencetak: -25000
    print(makan.to_dict())     # Harus mencetak dictionary lengkap dengan tanggal