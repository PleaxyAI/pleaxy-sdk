from typing import Literal, Set, cast

PaymentHistoryEntryAction = Literal[
    "bank_file",
    "credit_applied",
    "credit_removed",
    "export_withdrawn",
    "exported",
    "held_back_paid",
    "problem_answered",
    "problem_reported",
    "record_withdrawn",
    "recorded",
    "remittance_sent",
    "settled",
    "settlement_undone",
    "stripe_failed",
    "stripe_released",
    "stripe_started",
    "stripe_succeeded",
]

PAYMENT_HISTORY_ENTRY_ACTION_VALUES: Set[PaymentHistoryEntryAction] = {
    "bank_file",
    "credit_applied",
    "credit_removed",
    "export_withdrawn",
    "exported",
    "held_back_paid",
    "problem_answered",
    "problem_reported",
    "record_withdrawn",
    "recorded",
    "remittance_sent",
    "settled",
    "settlement_undone",
    "stripe_failed",
    "stripe_released",
    "stripe_started",
    "stripe_succeeded",
}


def check_payment_history_entry_action(value: str) -> PaymentHistoryEntryAction:
    if value in PAYMENT_HISTORY_ENTRY_ACTION_VALUES:
        return cast(PaymentHistoryEntryAction, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PAYMENT_HISTORY_ENTRY_ACTION_VALUES!r}"
    )
