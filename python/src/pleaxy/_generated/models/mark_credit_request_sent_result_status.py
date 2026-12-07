from typing import Literal, Set, cast

MarkCreditRequestSentResultStatus = Literal["closed", "draft", "requested"]

MARK_CREDIT_REQUEST_SENT_RESULT_STATUS_VALUES: Set[
    MarkCreditRequestSentResultStatus
] = {
    "closed",
    "draft",
    "requested",
}


def check_mark_credit_request_sent_result_status(
    value: str,
) -> MarkCreditRequestSentResultStatus:
    if value in MARK_CREDIT_REQUEST_SENT_RESULT_STATUS_VALUES:
        return cast(MarkCreditRequestSentResultStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {MARK_CREDIT_REQUEST_SENT_RESULT_STATUS_VALUES!r}"
    )
