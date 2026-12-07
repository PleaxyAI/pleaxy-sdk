from typing import Literal, Set, cast

KeepCreditRequestFindingsResultStatus = Literal["closed", "draft", "requested"]

KEEP_CREDIT_REQUEST_FINDINGS_RESULT_STATUS_VALUES: Set[
    KeepCreditRequestFindingsResultStatus
] = {
    "closed",
    "draft",
    "requested",
}


def check_keep_credit_request_findings_result_status(
    value: str,
) -> KeepCreditRequestFindingsResultStatus:
    if value in KEEP_CREDIT_REQUEST_FINDINGS_RESULT_STATUS_VALUES:
        return cast(KeepCreditRequestFindingsResultStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {KEEP_CREDIT_REQUEST_FINDINGS_RESULT_STATUS_VALUES!r}"
    )
