from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.supplier_bank_account_reveals_item_by import (
        SupplierBankAccountRevealsItemBy,
    )
    from ..models.supplier_bank_account_reveals_item_via import (
        SupplierBankAccountRevealsItemVia,
    )


T = TypeVar("T", bound="SupplierBankAccountRevealsItem")


@_attrs_define
class SupplierBankAccountRevealsItem:
    """
    Attributes:
        at (str | Unset):
        by (SupplierBankAccountRevealsItemBy | Unset):
        via (SupplierBankAccountRevealsItemVia | Unset):
    """

    at: str | Unset = UNSET
    by: SupplierBankAccountRevealsItemBy | Unset = UNSET
    via: SupplierBankAccountRevealsItemVia | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at = self.at

        by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.by, Unset):
            by = self.by.to_dict()

        via: dict[str, Any] | Unset = UNSET
        if not isinstance(self.via, Unset):
            via = self.via.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if at is not UNSET:
            field_dict["at"] = at
        if by is not UNSET:
            field_dict["by"] = by
        if via is not UNSET:
            field_dict["via"] = via

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.supplier_bank_account_reveals_item_by import (
            SupplierBankAccountRevealsItemBy,
        )
        from ..models.supplier_bank_account_reveals_item_via import (
            SupplierBankAccountRevealsItemVia,
        )

        d = dict(src_dict)
        at = d.pop("at", UNSET)

        _by = d.pop("by", UNSET)
        by: SupplierBankAccountRevealsItemBy | Unset
        if isinstance(_by, Unset):
            by = UNSET
        else:
            by = SupplierBankAccountRevealsItemBy.from_dict(_by)

        _via = d.pop("via", UNSET)
        via: SupplierBankAccountRevealsItemVia | Unset
        if isinstance(_via, Unset):
            via = UNSET
        else:
            via = SupplierBankAccountRevealsItemVia.from_dict(_via)

        supplier_bank_account_reveals_item = cls(
            at=at,
            by=by,
            via=via,
        )

        supplier_bank_account_reveals_item.additional_properties = d
        return supplier_bank_account_reveals_item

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
