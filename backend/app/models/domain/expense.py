EXPENSE_CATEGORIES = [
    "travel",
    "meals",
    "accommodation",
    "office_supplies",
    "client_entertainment",
    "training",
    "other",
]

EXPENSE_STATUSES = ["pending", "approved", "rejected", "paid"]

VALID_STATUS_TRANSITIONS = {
    "pending": ["approved", "rejected"],
    "approved": ["paid", "rejected"],
    "rejected": [],
    "paid": [],
}
