from typing import Literal, cast

ReconciliationResultStatus = Literal["disputed", "matched", "pending", "unverified"]

RECONCILIATION_RESULT_STATUS_VALUES: set[ReconciliationResultStatus] = {
    "disputed",
    "matched",
    "pending",
    "unverified",
}


def check_reconciliation_result_status(value: str) -> ReconciliationResultStatus:
    if value in RECONCILIATION_RESULT_STATUS_VALUES:
        return cast(ReconciliationResultStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RECONCILIATION_RESULT_STATUS_VALUES!r}"
    )
