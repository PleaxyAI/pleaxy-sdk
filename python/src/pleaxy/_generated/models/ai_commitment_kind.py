from typing import Literal, Set, cast

AiCommitmentKind = Literal["capacity", "seats", "spend"]

AI_COMMITMENT_KIND_VALUES: Set[AiCommitmentKind] = {
    "capacity",
    "seats",
    "spend",
}


def check_ai_commitment_kind(value: str) -> AiCommitmentKind:
    if value in AI_COMMITMENT_KIND_VALUES:
        return cast(AiCommitmentKind, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AI_COMMITMENT_KIND_VALUES!r}"
    )
