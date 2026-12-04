from fraud_risk.engine import score_transaction
from fraud_risk.samples import SAMPLE_TRANSACTIONS

def main():
    for txn in SAMPLE_TRANSACTIONS:
        score, case = score_transaction(txn)
        if case:
            print(case.case_id, score, ",".join(case.reasons))

if __name__ == "__main__":
    main()
