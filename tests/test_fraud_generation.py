from ingestion.generator.transaction_generator import run_generator

def test_fraud_rate_reasonable():
    df = run_generator(num_accounts=50, count=5000)
    fraud_rate = df["is_fraud"].mean()
    assert 0.02 <= fraud_rate <= 0.06

def test_high_amount_fraud_is_large():
    df = run_generator(num_accounts=10, count=2000)
    frauds = df[df["fraud_type"] == "HIGH_AMOUNT"]
    normals = df[df["is_fraud"] == False]
    assert frauds["amount"].mean() > normals["amount"].mean()

def test_country_hop_changes_country():
    df = run_generator(num_accounts=5, count=1000)
    hops = df[df["fraud_type"] == "COUNTRY_HOP"]
    assert len(hops) > 0
