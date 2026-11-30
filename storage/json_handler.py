import os
import json
from models.transaction import Transaction, Income, Expense

class JSONHandler:
    def __init__(self, filepath):
        self.filepath = filepath

    def _ensure_directory_exists(self):
        directory = os.path.dirname(self.filepath)
        if not os.path.exists(directory):
            os.makedirs(directory)

    def save_transactions(self, transactions):
