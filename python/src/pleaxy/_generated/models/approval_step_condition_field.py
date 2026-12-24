from typing import Literal, cast

ApprovalStepConditionField = Literal[
    "amount", "answer", "costCenter", "glCode", "requester", "requestType", "supplier"
]

APPROVAL_STEP_CONDITION_FIELD_VALUES: set[ApprovalStepConditionField] = {
    "amount",
    "answer",
    "costCenter",
    "glCode",
    "requester",
    "requestType",
    "supplier",
}


def check_approval_step_condition_field(value: str) -> ApprovalStepConditionField:
    if value in APPROVAL_STEP_CONDITION_FIELD_VALUES:
        return cast(ApprovalStepConditionField, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {APPROVAL_STEP_CONDITION_FIELD_VALUES!r}"
    )
