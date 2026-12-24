from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.supplier_risk_flagged_answers_state import (
    SupplierRiskFlaggedAnswersState,
    check_supplier_risk_flagged_answers_state,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierRiskFlaggedAnswers")


@_attrs_define
class SupplierRiskFlaggedAnswers:
    """
    Attributes:
        state (SupplierRiskFlaggedAnswersState | Unset):
        count (float | Unset):
    """

    state: SupplierRiskFlaggedAnswersState | Unset = UNSET
    count: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        count = self.count

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if state is not UNSET:
            field_dict["state"] = state
        if count is not UNSET:
            field_dict["count"] = count

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _state = d.pop("state", UNSET)
        state: SupplierRiskFlaggedAnswersState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_supplier_risk_flagged_answers_state(_state)

        count = d.pop("count", UNSET)

        supplier_risk_flagged_answers = cls(
            state=state,
            count=count,
        )

        supplier_risk_flagged_answers.additional_properties = d
        return supplier_risk_flagged_answers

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
