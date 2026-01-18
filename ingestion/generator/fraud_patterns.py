import random
from .config import COUNTRIES

def high_amount_fraud(txn, account):
    txn["amount"] = round(account.avg_amount * random.uniform(10, 20), 2)
    txn["fraud_type"] = "HIGH_AMOUNT"
    return txn

def velocity_fraud(txn, account):
    txn["fraud_type"] = "VELOCITY"
    return txn

def country_hop_fraud(txn, account):
    txn["merchant_country"] = random.choice(
        [c for c in COUNTRIES if c != account.last_country]
    )
    txn["fraud_type"] = "COUNTRY_HOP"
    return txn

FRAUD_FUNCTIONS = {
    "HIGH_AMOUNT": high_amount_fraud,
    "VELOCITY": velocity_fraud,
    "COUNTRY_HOP": country_hop_fraud,
}