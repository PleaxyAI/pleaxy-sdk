from typing import Literal, Set, cast

CreditRequestHistoryEntryAnswer = Literal["accepted", "contested"]

CREDIT_REQUEST_HISTORY_ENTRY_ANSWER_VALUES: Set[CreditRequestHistoryEntryAnswer] = {
    "accepted",
    "contested",
}


def check_credit_request_history_entry_answer(
    value: str,
) -> CreditRequestHistoryEntryAnswer:
    if value in CREDIT_REQUEST_HISTORY_ENTRY_ANSWER_VALUES:
        return cast(CreditRequestHistoryEntryAnswer, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREDIT_REQUEST_HISTORY_ENTRY_ANSWER_VALUES!r}"
    )
