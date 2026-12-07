from typing import Literal, Set, cast

CreditRequestHistoryEntryAction = Literal[
    "answered",
    "closed",
    "created",
    "credit_note_linked",
    "credit_note_unlinked",
    "credit_note_withdrawn",
    "delivery_failed",
    "escalated",
    "findings_removed",
    "protested",
    "queued",
    "reminded",
    "reopened",
    "replied",
    "requested",
]

CREDIT_REQUEST_HISTORY_ENTRY_ACTION_VALUES: Set[CreditRequestHistoryEntryAction] = {
    "answered",
    "closed",
    "created",
    "credit_note_linked",
    "credit_note_unlinked",
    "credit_note_withdrawn",
    "delivery_failed",
    "escalated",
    "findings_removed",
    "protested",
    "queued",
    "reminded",
    "reopened",
    "replied",
    "requested",
}


def check_credit_request_history_entry_action(
    value: str,
) -> CreditRequestHistoryEntryAction:
    if value in CREDIT_REQUEST_HISTORY_ENTRY_ACTION_VALUES:
        return cast(CreditRequestHistoryEntryAction, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREDIT_REQUEST_HISTORY_ENTRY_ACTION_VALUES!r}"
    )
