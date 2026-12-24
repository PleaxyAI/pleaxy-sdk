from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.supplier_risk_bank_state import (
    SupplierRiskBankState,
    check_supplier_risk_bank_state,
)
from ..models.supplier_risk_bank_status import (
    SupplierRiskBankStatus,
    check_supplier_risk_bank_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierRiskBank")


@_attrs_define
class SupplierRiskBank:
    """
    Attributes:
        state (SupplierRiskBankState | Unset):
        waiting (float | Unset):
        status (SupplierRiskBankStatus | Unset):
    """

    state: SupplierRiskBankState | Unset = UNSET
    waiting: float | Unset = UNSET
    status: SupplierRiskBankStatus | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        waiting = self.waiting

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if state is not UNSET:
            field_dict["state"] = state
        if waiting is not UNSET:
            field_dict["waiting"] = waiting
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _state = d.pop("state", UNSET)
        state: SupplierRiskBankState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_supplier_risk_bank_state(_state)

        waiting = d.pop("waiting", UNSET)

        _status = d.pop("status", UNSET)
        status: SupplierRiskBankStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_supplier_risk_bank_status(_status)

        supplier_risk_bank = cls(
            state=state,
            waiting=waiting,
            status=status,
        )

        supplier_risk_bank.additional_properties = d
        return supplier_risk_bank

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
