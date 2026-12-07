from typing import Literal, Set, cast

CreditRequestHistoryEntryReason = Literal[
    "contested",
    "email_off",
    "email_refused",
    "invoice_due",
    "no_answer",
    "no_channel",
    "no_credit_note",
    "replied",
]

CREDIT_REQUEST_HISTORY_ENTRY_REASON_VALUES: Set[CreditRequestHistoryEntryReason] = {
    "contested",
    "email_off",
    "email_refused",
    "invoice_due",
    "no_answer",
    "no_channel",
    "no_credit_note",
    "replied",
}


def check_credit_request_history_entry_reason(
    value: str,
) -> CreditRequestHistoryEntryReason:
    if value in CREDIT_REQUEST_HISTORY_ENTRY_REASON_VALUES:
        return cast(CreditRequestHistoryEntryReason, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREDIT_REQUEST_HISTORY_ENTRY_REASON_VALUES!r}"
    )
