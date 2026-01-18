import uuid
import random
import argparse
from datetime import datetime, timedelta
import pandas as pd

from .account_state import AccountState
from .fraud_patterns import FRAUD_FUNCTIONS
from .config import FRAUD_RATE, FRAUD_TYPES, MERCHANTS

def generate_transaction(account):
    amount = max(random.normalvariate(account.avg_amount, account.avg_amount * 0.2), 1)

    return {
        "transaction_id": str(uuid.uuid4()),
        "account_id": account.account_id,
        "amount": round(amount, 2),
        "merchant": random.choice(MERCHANTS),
        "merchant_country": account.last_country,
        "transaction_ts": datetime.utcnow(),
        "is_fraud": False,
        "fraud_type": None,
    }

def maybe_inject_fraud(txn, account):
    if random.random() < FRAUD_RATE:
        fraud_type = random.choices(
            list(FRAUD_TYPES.keys()),
            weights=FRAUD_TYPES.values()
        )[0]
        txn = FRAUD_FUNCTIONS[fraud_type](txn, account)
        txn["is_fraud"] = True
    return txn

def run_generator(num_accounts, count):
    accounts = {f"acc_{i}": AccountState(f"acc_{i}") for i in range(num_accounts)}
    records = []

    for _ in range(count):
        account = random.choice(list(accounts.values()))
        txn = generate_transaction(account)
        txn = maybe_inject_fraud(txn, account)
        account.update(txn)
        records.append(txn)

    return pd.DataFrame(records)

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--accounts", type=int, default=100)
    parser.add_argument("--count", type=int, default=10000)
    parser.add_argument("--output", type=str, default="transactions.csv")
    args = parser.parse_args()

    df = run_generator(args.accounts, args.count)
    df.to_csv(args.output, index=False)
    print(df["is_fraud"].value_counts(normalize=True))

if __name__ == "__main__":
    main()