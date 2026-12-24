from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invoice_source_document_content_type import (
    InvoiceSourceDocumentContentType,
    check_invoice_source_document_content_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="InvoiceSourceDocument")


@_attrs_define
class InvoiceSourceDocument:
    """
    Attributes:
        import_id (str | Unset):
        file_name (str | Unset):
        content_type (InvoiceSourceDocumentContentType | Unset):
        stated_po_number (str | Unset):
    """

    import_id: str | Unset = UNSET
    file_name: str | Unset = UNSET
    content_type: InvoiceSourceDocumentContentType | Unset = UNSET
    stated_po_number: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        import_id = self.import_id

        file_name = self.file_name

        content_type: str | Unset = UNSET
        if not isinstance(self.content_type, Unset):
            content_type = self.content_type

        stated_po_number = self.stated_po_number

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if import_id is not UNSET:
            field_dict["importId"] = import_id
        if file_name is not UNSET:
            field_dict["fileName"] = file_name
        if content_type is not UNSET:
            field_dict["contentType"] = content_type
        if stated_po_number is not UNSET:
            field_dict["statedPoNumber"] = stated_po_number

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        import_id = d.pop("importId", UNSET)

        file_name = d.pop("fileName", UNSET)

        _content_type = d.pop("contentType", UNSET)
        content_type: InvoiceSourceDocumentContentType | Unset
        if isinstance(_content_type, Unset):
            content_type = UNSET
        else:
            content_type = check_invoice_source_document_content_type(_content_type)

        stated_po_number = d.pop("statedPoNumber", UNSET)

        invoice_source_document = cls(
            import_id=import_id,
            file_name=file_name,
            content_type=content_type,
            stated_po_number=stated_po_number,
        )

        invoice_source_document.additional_properties = d
        return invoice_source_document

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
