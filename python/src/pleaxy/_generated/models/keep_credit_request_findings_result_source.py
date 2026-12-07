from typing import Literal, Set, cast

KeepCreditRequestFindingsResultSource = Literal["audit", "invoice"]

KEEP_CREDIT_REQUEST_FINDINGS_RESULT_SOURCE_VALUES: Set[
    KeepCreditRequestFindingsResultSource
] = {
    "audit",
    "invoice",
}


def check_keep_credit_request_findings_result_source(
    value: str,
) -> KeepCreditRequestFindingsResultSource:
    if value in KEEP_CREDIT_REQUEST_FINDINGS_RESULT_SOURCE_VALUES:
        return cast(KeepCreditRequestFindingsResultSource, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {KEEP_CREDIT_REQUEST_FINDINGS_RESULT_SOURCE_VALUES!r}"
    )
