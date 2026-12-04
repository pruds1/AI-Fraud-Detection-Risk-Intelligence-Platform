from fraud_risk.models import Case, Transaction

WEIGHTS = {"amount_spike": 0.35, "new_device": 0.25, "country_change": 0.25, "velocity": 0.15}

def reasons_for(txn: Transaction) -> list:
    found = []
    if txn.baseline_amount > 0 and txn.amount > txn.baseline_amount * 4:
        found.append("amount_spike")
    if not txn.known_device:
        found.append("new_device")
    if txn.country != txn.home_country:
        found.append("country_change")
    if txn.minutes_since_previous < 5:
        found.append("velocity")
    return found

def score_transaction(txn: Transaction, threshold: float = 0.5):
    reasons = reasons_for(txn)
    score = sum(WEIGHTS[reason] for reason in reasons)
    if score < threshold:
        return score, None
    return score, Case("case-" + txn.transaction_id, txn.transaction_id, score, reasons)
