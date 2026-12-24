from typing import Literal, cast

CreditRequestHistoryEntryOutcome = Literal[
    "credited", "declined", "partly_credited", "withdrawn"
]

CREDIT_REQUEST_HISTORY_ENTRY_OUTCOME_VALUES: set[CreditRequestHistoryEntryOutcome] = {
    "credited",
    "declined",
    "partly_credited",
    "withdrawn",
}


def check_credit_request_history_entry_outcome(
    value: str,
) -> CreditRequestHistoryEntryOutcome:
    if value in CREDIT_REQUEST_HISTORY_ENTRY_OUTCOME_VALUES:
        return cast(CreditRequestHistoryEntryOutcome, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREDIT_REQUEST_HISTORY_ENTRY_OUTCOME_VALUES!r}"
    )
