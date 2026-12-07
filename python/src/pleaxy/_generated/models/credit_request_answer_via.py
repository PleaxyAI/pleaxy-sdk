from typing import Literal, Set, cast

CreditRequestAnswerVia = Literal["app", "link"]

CREDIT_REQUEST_ANSWER_VIA_VALUES: Set[CreditRequestAnswerVia] = {
    "app",
    "link",
}


def check_credit_request_answer_via(value: str) -> CreditRequestAnswerVia:
    if value in CREDIT_REQUEST_ANSWER_VIA_VALUES:
        return cast(CreditRequestAnswerVia, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREDIT_REQUEST_ANSWER_VIA_VALUES!r}"
    )
