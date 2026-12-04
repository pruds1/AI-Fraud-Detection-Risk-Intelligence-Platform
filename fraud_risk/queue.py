from fraud_risk.engine import score_transaction
from fraud_risk.models import Case, Transaction

class ReviewQueue:
    def __init__(self, threshold: float = 0.5):
        self.threshold = threshold
        self.cases = {}

    def ingest(self, txn: Transaction):
        score, case = score_transaction(txn, self.threshold)
        if case is not None:
            self.cases[case.case_id] = case
        return score, case

    def open_cases(self) -> list:
        return [case for case in self.cases.values() if case.status == "open"]

    def assign(self, case_id: str, analyst: str) -> Case:
        case = self.cases[case_id]
        case.status = "assigned:" + analyst
        return case

    def close(self, case_id: str, outcome: str) -> Case:
        case = self.cases[case_id]
        case.status = outcome
        return case
