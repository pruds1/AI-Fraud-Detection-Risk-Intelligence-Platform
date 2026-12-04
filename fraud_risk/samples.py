from fraud_risk.models import Transaction

SAMPLE_TRANSACTIONS = [
    Transaction("t-1", "c-9", 42.0, "USD", "US", "phone-1", 400, 55, True, "US"),
    Transaction("t-2", "c-9", 980.0, "USD", "US", "browser-new", 2, 55, False, "US"),
    Transaction("t-3", "c-4", 120.0, "USD", "DE", "card-2", 30, 80, True, "US"),
]
