from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.approval_step_condition_field import (
    ApprovalStepConditionField,
    check_approval_step_condition_field,
)
from ..models.approval_step_condition_operator import (
    ApprovalStepConditionOperator,
    check_approval_step_condition_operator,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ApprovalStepCondition")


@_attrs_define
class ApprovalStepCondition:
    """
    Attributes:
        field (ApprovalStepConditionField | Unset):
        operator (ApprovalStepConditionOperator | Unset):
        value (float | str | Unset):
        question_id (str | Unset):
    """

    field: ApprovalStepConditionField | Unset = UNSET
    operator: ApprovalStepConditionOperator | Unset = UNSET
    value: float | str | Unset = UNSET
    question_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field: str | Unset = UNSET
        if not isinstance(self.field, Unset):
            field = self.field

        operator: str | Unset = UNSET
        if not isinstance(self.operator, Unset):
            operator = self.operator

        value: float | str | Unset
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        question_id = self.question_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field is not UNSET:
            field_dict["field"] = field
        if operator is not UNSET:
            field_dict["operator"] = operator
        if value is not UNSET:
            field_dict["value"] = value
        if question_id is not UNSET:
            field_dict["questionId"] = question_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _field = d.pop("field", UNSET)
        field: ApprovalStepConditionField | Unset
        if isinstance(_field, Unset):
            field = UNSET
        else:
            field = check_approval_step_condition_field(_field)

        _operator = d.pop("operator", UNSET)
        operator: ApprovalStepConditionOperator | Unset
        if isinstance(_operator, Unset):
            operator = UNSET
        else:
            operator = check_approval_step_condition_operator(_operator)

        def _parse_value(data: object) -> float | str | Unset:
            if isinstance(data, Unset):
                return data
            return cast(float | str | Unset, data)

        value = _parse_value(d.pop("value", UNSET))

        question_id = d.pop("questionId", UNSET)

        approval_step_condition = cls(
            field=field,
            operator=operator,
            value=value,
            question_id=question_id,
        )

        approval_step_condition.additional_properties = d
        return approval_step_condition

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
