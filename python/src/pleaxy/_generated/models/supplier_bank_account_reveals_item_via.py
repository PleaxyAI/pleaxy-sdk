from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.supplier_bank_account_reveals_item_via_bank_file import (
    SupplierBankAccountRevealsItemViaBankFile,
    check_supplier_bank_account_reveals_item_via_bank_file,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierBankAccountRevealsItemVia")


@_attrs_define
class SupplierBankAccountRevealsItemVia:
    """
    Attributes:
        bank_file (SupplierBankAccountRevealsItemViaBankFile | Unset):
        export_id (str | Unset):
    """

    bank_file: SupplierBankAccountRevealsItemViaBankFile | Unset = UNSET
    export_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        bank_file: str | Unset = UNSET
        if not isinstance(self.bank_file, Unset):
            bank_file = self.bank_file

        export_id = self.export_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if bank_file is not UNSET:
            field_dict["bankFile"] = bank_file
        if export_id is not UNSET:
            field_dict["exportId"] = export_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _bank_file = d.pop("bankFile", UNSET)
        bank_file: SupplierBankAccountRevealsItemViaBankFile | Unset
        if isinstance(_bank_file, Unset):
            bank_file = UNSET
        else:
            bank_file = check_supplier_bank_account_reveals_item_via_bank_file(
                _bank_file
            )

        export_id = d.pop("exportId", UNSET)

        supplier_bank_account_reveals_item_via = cls(
            bank_file=bank_file,
            export_id=export_id,
        )

        supplier_bank_account_reveals_item_via.additional_properties = d
        return supplier_bank_account_reveals_item_via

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
