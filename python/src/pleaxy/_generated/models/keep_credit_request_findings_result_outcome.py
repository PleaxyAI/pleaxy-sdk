from typing import Literal, Set, cast

KeepCreditRequestFindingsResultOutcome = Literal[
    "credited", "declined", "partly_credited", "withdrawn"
]

KEEP_CREDIT_REQUEST_FINDINGS_RESULT_OUTCOME_VALUES: Set[
    KeepCreditRequestFindingsResultOutcome
] = {
    "credited",
    "declined",
    "partly_credited",
    "withdrawn",
}


def check_keep_credit_request_findings_result_outcome(
    value: str,
) -> KeepCreditRequestFindingsResultOutcome:
    if value in KEEP_CREDIT_REQUEST_FINDINGS_RESULT_OUTCOME_VALUES:
        return cast(KeepCreditRequestFindingsResultOutcome, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {KEEP_CREDIT_REQUEST_FINDINGS_RESULT_OUTCOME_VALUES!r}"
    )
