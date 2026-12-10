from typing import Literal, Set, cast

AnswerClaimInputKind = Literal["accepted", "contested"]

ANSWER_CLAIM_INPUT_KIND_VALUES: Set[AnswerClaimInputKind] = {
    "accepted",
    "contested",
}


def check_answer_claim_input_kind(value: str) -> AnswerClaimInputKind:
    if value in ANSWER_CLAIM_INPUT_KIND_VALUES:
        return cast(AnswerClaimInputKind, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ANSWER_CLAIM_INPUT_KIND_VALUES!r}"
    )
