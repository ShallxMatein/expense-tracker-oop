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

    def __str__(self) -> str:
        tanda = "+" if self.get_impact() > 0 else "-"
        return f"[{self.date}] {self.category}: {tanda}Rp{self.amount:,.2f} ({self.description})"

class Income(Transaction):
    def get_impact(self):
        return self.amount

class Expense(Transaction):
    def get_impact(self):
        return -self.amount