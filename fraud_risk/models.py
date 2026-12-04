from dataclasses import dataclass, field

@dataclass
class Transaction:
    transaction_id: str
    customer_id: str
    amount: float
    currency: str
    country: str
    device_id: str
    minutes_since_previous: float
    baseline_amount: float
    known_device: bool
    home_country: str

@dataclass
class Case:
    case_id: str
    transaction_id: str
    score: float
    reasons: list = field(default_factory=list)
    status: str = "open"
