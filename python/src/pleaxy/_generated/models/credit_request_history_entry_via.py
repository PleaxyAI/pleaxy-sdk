from typing import Literal, cast

CreditRequestHistoryEntryVia = Literal["pleaxy"]

CREDIT_REQUEST_HISTORY_ENTRY_VIA_VALUES: set[CreditRequestHistoryEntryVia] = {
    "pleaxy",
}


def check_credit_request_history_entry_via(value: str) -> CreditRequestHistoryEntryVia:
    if value in CREDIT_REQUEST_HISTORY_ENTRY_VIA_VALUES:
        return cast(CreditRequestHistoryEntryVia, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREDIT_REQUEST_HISTORY_ENTRY_VIA_VALUES!r}"
    )
