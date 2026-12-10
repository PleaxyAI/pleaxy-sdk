from typing import Literal, Set, cast

ClaimAnswerDraftKind = Literal["accepted", "contested"]

CLAIM_ANSWER_DRAFT_KIND_VALUES: Set[ClaimAnswerDraftKind] = {
    "accepted",
    "contested",
}


def check_claim_answer_draft_kind(value: str) -> ClaimAnswerDraftKind:
    if value in CLAIM_ANSWER_DRAFT_KIND_VALUES:
        return cast(ClaimAnswerDraftKind, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CLAIM_ANSWER_DRAFT_KIND_VALUES!r}"
    )
