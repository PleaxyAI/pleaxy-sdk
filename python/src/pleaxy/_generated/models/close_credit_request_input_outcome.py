from typing import Literal, Set, cast

CloseCreditRequestInputOutcome = Literal["credited", "declined", "withdrawn"]

CLOSE_CREDIT_REQUEST_INPUT_OUTCOME_VALUES: Set[CloseCreditRequestInputOutcome] = {
    "credited",
    "declined",
    "withdrawn",
}


def check_close_credit_request_input_outcome(
    value: str,
) -> CloseCreditRequestInputOutcome:
    if value in CLOSE_CREDIT_REQUEST_INPUT_OUTCOME_VALUES:
        return cast(CloseCreditRequestInputOutcome, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CLOSE_CREDIT_REQUEST_INPUT_OUTCOME_VALUES!r}"
    )
