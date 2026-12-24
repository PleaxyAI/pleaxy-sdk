from typing import Literal, cast

ApprovalStageGroupDefMode = Literal["parallel", "sequential"]

APPROVAL_STAGE_GROUP_DEF_MODE_VALUES: set[ApprovalStageGroupDefMode] = {
    "parallel",
    "sequential",
}


def check_approval_stage_group_def_mode(value: str) -> ApprovalStageGroupDefMode:
    if value in APPROVAL_STAGE_GROUP_DEF_MODE_VALUES:
        return cast(ApprovalStageGroupDefMode, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {APPROVAL_STAGE_GROUP_DEF_MODE_VALUES!r}"
    )
