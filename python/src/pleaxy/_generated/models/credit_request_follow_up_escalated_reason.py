from typing import Literal, Set, cast

CreditRequestFollowUpEscalatedReason = Literal[
    "contested", "invoice_due", "no_answer", "no_credit_note", "replied"
]

CREDIT_REQUEST_FOLLOW_UP_ESCALATED_REASON_VALUES: Set[
    CreditRequestFollowUpEscalatedReason
] = {
    "contested",
    "invoice_due",
    "no_answer",
    "no_credit_note",
    "replied",
}


def check_credit_request_follow_up_escalated_reason(
    value: str,
) -> CreditRequestFollowUpEscalatedReason:
    if value in CREDIT_REQUEST_FOLLOW_UP_ESCALATED_REASON_VALUES:
        return cast(CreditRequestFollowUpEscalatedReason, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREDIT_REQUEST_FOLLOW_UP_ESCALATED_REASON_VALUES!r}"
    )
