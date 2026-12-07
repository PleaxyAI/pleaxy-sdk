from typing import Literal, Set, cast

CreditRequestAnswerKind = Literal["accepted", "contested"]

CREDIT_REQUEST_ANSWER_KIND_VALUES: Set[CreditRequestAnswerKind] = {
    "accepted",
    "contested",
}


def check_credit_request_answer_kind(value: str) -> CreditRequestAnswerKind:
    if value in CREDIT_REQUEST_ANSWER_KIND_VALUES:
        return cast(CreditRequestAnswerKind, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREDIT_REQUEST_ANSWER_KIND_VALUES!r}"
    )
