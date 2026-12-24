from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractSupplierViewSourceQuote")


@_attrs_define
class ContractSupplierViewSourceQuote:
    """
    Attributes:
        quote_import_id (str | Unset):
        file_name (str | Unset):
        added_at (str | Unset):
    """

    quote_import_id: str | Unset = UNSET
    file_name: str | Unset = UNSET
    added_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        quote_import_id = self.quote_import_id

        file_name = self.file_name

        added_at = self.added_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if quote_import_id is not UNSET:
            field_dict["quoteImportId"] = quote_import_id
        if file_name is not UNSET:
            field_dict["fileName"] = file_name
        if added_at is not UNSET:
            field_dict["addedAt"] = added_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        quote_import_id = d.pop("quoteImportId", UNSET)

        file_name = d.pop("fileName", UNSET)

        added_at = d.pop("addedAt", UNSET)

        contract_supplier_view_source_quote = cls(
            quote_import_id=quote_import_id,
            file_name=file_name,
            added_at=added_at,
        )

        contract_supplier_view_source_quote.additional_properties = d
        return contract_supplier_view_source_quote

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
