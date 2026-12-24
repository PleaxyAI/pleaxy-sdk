from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.cap_finding_type import CapFindingType, check_cap_finding_type
from ..types import UNSET, Unset

T = TypeVar("T", bound="CapFinding")


@_attrs_define
class CapFinding:
    """
    Attributes:
        type_ (CapFindingType | Unset):
        billed (float | Unset):
        projected (float | Unset):
        total (float | Unset):
        cap (float | Unset):
        excess (float | Unset):
        contract_id (str | Unset):
        contract_title (str | Unset):
        supplier (str | Unset):
        currency (str | Unset):
    """

    type_: CapFindingType | Unset = UNSET
    billed: float | Unset = UNSET
    projected: float | Unset = UNSET
    total: float | Unset = UNSET
    cap: float | Unset = UNSET
    excess: float | Unset = UNSET
    contract_id: str | Unset = UNSET
    contract_title: str | Unset = UNSET
    supplier: str | Unset = UNSET
    currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        billed = self.billed

        projected = self.projected

        total = self.total

        cap = self.cap

        excess = self.excess

        contract_id = self.contract_id

        contract_title = self.contract_title

        supplier = self.supplier

        currency = self.currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if billed is not UNSET:
            field_dict["billed"] = billed
        if projected is not UNSET:
            field_dict["projected"] = projected
        if total is not UNSET:
            field_dict["total"] = total
        if cap is not UNSET:
            field_dict["cap"] = cap
        if excess is not UNSET:
            field_dict["excess"] = excess
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if contract_title is not UNSET:
            field_dict["contractTitle"] = contract_title
        if supplier is not UNSET:
            field_dict["supplier"] = supplier
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: CapFindingType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_cap_finding_type(_type_)

        billed = d.pop("billed", UNSET)

        projected = d.pop("projected", UNSET)

        total = d.pop("total", UNSET)

        cap = d.pop("cap", UNSET)

        excess = d.pop("excess", UNSET)

        contract_id = d.pop("contractId", UNSET)

        contract_title = d.pop("contractTitle", UNSET)

        supplier = d.pop("supplier", UNSET)

        currency = d.pop("currency", UNSET)

        cap_finding = cls(
            type_=type_,
            billed=billed,
            projected=projected,
            total=total,
            cap=cap,
            excess=excess,
            contract_id=contract_id,
            contract_title=contract_title,
            supplier=supplier,
            currency=currency,
        )

        cap_finding.additional_properties = d
        return cap_finding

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
