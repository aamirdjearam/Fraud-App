from datetime import datetime, timedelta
import random
from .config import COUNTRIES


class AccountState:
    def __init__(self, account_id):
        self.account_id = account_id
        self.avg_amount = random.uniform(20, 200)
        self.last_country = random.choice(COUNTRIES)
        self.recent_txns = []

    def update(self, txn):
        self.avg_amount = (self.avg_amount + txn["amount"]) / 2
        self.last_country = txn["merchant_country"]
        self.recent_txns.append(txn["transaction_ts"])

        cutoff = txn["transaction_ts"] - timedelta(minutes=5)
        self.recent_txns = [t for t in self.recent_txns if t > cutoff]
