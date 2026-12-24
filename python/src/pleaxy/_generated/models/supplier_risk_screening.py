from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.supplier_risk_screening_state import (
    SupplierRiskScreeningState,
    check_supplier_risk_screening_state,
)
from ..models.supplier_risk_screening_status import (
    SupplierRiskScreeningStatus,
    check_supplier_risk_screening_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierRiskScreening")


@_attrs_define
class SupplierRiskScreening:
    """
    Attributes:
        state (SupplierRiskScreeningState | Unset):
        status (SupplierRiskScreeningStatus | Unset):
        checked_at (str | Unset):
    """

    state: SupplierRiskScreeningState | Unset = UNSET
    status: SupplierRiskScreeningStatus | Unset = UNSET
    checked_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        checked_at = self.checked_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if state is not UNSET:
            field_dict["state"] = state
        if status is not UNSET:
            field_dict["status"] = status
        if checked_at is not UNSET:
            field_dict["checkedAt"] = checked_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _state = d.pop("state", UNSET)
        state: SupplierRiskScreeningState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_supplier_risk_screening_state(_state)

        _status = d.pop("status", UNSET)
        status: SupplierRiskScreeningStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_supplier_risk_screening_status(_status)

        checked_at = d.pop("checkedAt", UNSET)

        supplier_risk_screening = cls(
            state=state,
            status=status,
            checked_at=checked_at,
        )

        supplier_risk_screening.additional_properties = d
        return supplier_risk_screening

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
