import os
import json
from models.transaction import Transaction, Income, Expense

class JSONHandler:
    def __init__(self, filepath: str = "data/transactions.json"):
        self.filepath = filepath
        self._ensure_directory_exists()

    def _ensure_directory_exists(self):
        directory = os.path.dirname(self.filepath)
        if directory and not os.path.exists(directory):
            os.makedirs(directory)

    def save_transactions(self, transactions):
        data = []
        for i in transactions:
            data.append(i.to_dict())

        with open(self.filepath, mode="w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    def load_transactions(self):
        if not os.path.exists(self.filepath):
            return []
        
        try:
            with open(self.filepath, mode="r", encoding="utf-8") as file:
                raw_data = json.load(file)
        except:
            return []

        transactions = []
        for item in raw_data:
            if item["type"] == "Income":
                obj = Income(item["amount"], item["category"], item["description"])
            elif item["type"] == "Expense":
                obj = Expense(item["amount"], item["category"], item["description"])
            else:
                continue

            obj.date = item["date"]
            transactions.append(obj)

        return transactions