import random

FRAUD_RATE = input("Fraud Rate")

FRAUD_TYPES = {
    "HIGH_AMOUNT": 0.4,
    "VELOCITY": 0.35,
    "COUNTRY_HOP": 0.25,
}

COUNTRIES = ["CA", "US", "GB", "DE", "RO", "BR"]
MERCHANTS = ["Amazon", "Walmart", "Uber", "Netflix", "CryptoX", "GiftCardsLtd"]

MAX_TXNS_PER_MIN = 6
SEED = 42
random.seed(SEED)