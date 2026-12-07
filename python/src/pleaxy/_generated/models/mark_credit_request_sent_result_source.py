from typing import Literal, Set, cast

MarkCreditRequestSentResultSource = Literal["audit", "invoice"]

MARK_CREDIT_REQUEST_SENT_RESULT_SOURCE_VALUES: Set[
    MarkCreditRequestSentResultSource
] = {
    "audit",
    "invoice",
}


def check_mark_credit_request_sent_result_source(
    value: str,
) -> MarkCreditRequestSentResultSource:
    if value in MARK_CREDIT_REQUEST_SENT_RESULT_SOURCE_VALUES:
        return cast(MarkCreditRequestSentResultSource, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {MARK_CREDIT_REQUEST_SENT_RESULT_SOURCE_VALUES!r}"
    )
