from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateInvoiceResultSupplierCreditNoteExportsItem")


@_attrs_define
class CreateInvoiceResultSupplierCreditNoteExportsItem:
    """
    Attributes:
        export_id (str | Unset):
        exported_at (str | Unset):
    """

    export_id: str | Unset = UNSET
    exported_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        export_id = self.export_id

        exported_at = self.exported_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if export_id is not UNSET:
            field_dict["exportId"] = export_id
        if exported_at is not UNSET:
            field_dict["exportedAt"] = exported_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        export_id = d.pop("exportId", UNSET)

        exported_at = d.pop("exportedAt", UNSET)

        create_invoice_result_supplier_credit_note_exports_item = cls(
            export_id=export_id,
            exported_at=exported_at,
        )

        create_invoice_result_supplier_credit_note_exports_item.additional_properties = d
        return create_invoice_result_supplier_credit_note_exports_item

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
