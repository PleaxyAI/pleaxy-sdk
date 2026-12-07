from typing import Literal, Set, cast

AiCommitmentInputKind = Literal["capacity", "seats", "spend"]

AI_COMMITMENT_INPUT_KIND_VALUES: Set[AiCommitmentInputKind] = {
    "capacity",
    "seats",
    "spend",
}


def check_ai_commitment_input_kind(value: str) -> AiCommitmentInputKind:
    if value in AI_COMMITMENT_INPUT_KIND_VALUES:
        return cast(AiCommitmentInputKind, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AI_COMMITMENT_INPUT_KIND_VALUES!r}"
    )
