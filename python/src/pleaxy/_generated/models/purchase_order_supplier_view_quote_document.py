from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.purchase_order_supplier_view_quote_document_content_type import (
    PurchaseOrderSupplierViewQuoteDocumentContentType,
    check_purchase_order_supplier_view_quote_document_content_type,
)
from ..models.purchase_order_supplier_view_quote_document_document_type import (
    PurchaseOrderSupplierViewQuoteDocumentDocumentType,
    check_purchase_order_supplier_view_quote_document_document_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PurchaseOrderSupplierViewQuoteDocument")


@_attrs_define
class PurchaseOrderSupplierViewQuoteDocument:
    """
    Attributes:
        document_type (PurchaseOrderSupplierViewQuoteDocumentDocumentType | Unset):
        import_id (str | Unset):
        file_name (str | Unset):
        content_type (PurchaseOrderSupplierViewQuoteDocumentContentType | Unset):
        added_at (str | Unset):
        quote_number (str | Unset):
        valid_until (str | Unset):
    """

    document_type: PurchaseOrderSupplierViewQuoteDocumentDocumentType | Unset = UNSET
    import_id: str | Unset = UNSET
    file_name: str | Unset = UNSET
    content_type: PurchaseOrderSupplierViewQuoteDocumentContentType | Unset = UNSET
    added_at: str | Unset = UNSET
    quote_number: str | Unset = UNSET
    valid_until: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        document_type: str | Unset = UNSET
        if not isinstance(self.document_type, Unset):
            document_type = self.document_type

        import_id = self.import_id

        file_name = self.file_name

        content_type: str | Unset = UNSET
        if not isinstance(self.content_type, Unset):
            content_type = self.content_type

        added_at = self.added_at

        quote_number = self.quote_number

        valid_until = self.valid_until

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if document_type is not UNSET:
            field_dict["documentType"] = document_type
        if import_id is not UNSET:
            field_dict["importId"] = import_id
        if file_name is not UNSET:
            field_dict["fileName"] = file_name
        if content_type is not UNSET:
            field_dict["contentType"] = content_type
        if added_at is not UNSET:
            field_dict["addedAt"] = added_at
        if quote_number is not UNSET:
            field_dict["quoteNumber"] = quote_number
        if valid_until is not UNSET:
            field_dict["validUntil"] = valid_until

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _document_type = d.pop("documentType", UNSET)
        document_type: PurchaseOrderSupplierViewQuoteDocumentDocumentType | Unset
        if isinstance(_document_type, Unset):
            document_type = UNSET
        else:
            document_type = (
                check_purchase_order_supplier_view_quote_document_document_type(
                    _document_type
                )
            )

        import_id = d.pop("importId", UNSET)

        file_name = d.pop("fileName", UNSET)

        _content_type = d.pop("contentType", UNSET)
        content_type: PurchaseOrderSupplierViewQuoteDocumentContentType | Unset
        if isinstance(_content_type, Unset):
            content_type = UNSET
        else:
            content_type = (
                check_purchase_order_supplier_view_quote_document_content_type(
                    _content_type
                )
            )

        added_at = d.pop("addedAt", UNSET)

        quote_number = d.pop("quoteNumber", UNSET)

        valid_until = d.pop("validUntil", UNSET)

        purchase_order_supplier_view_quote_document = cls(
            document_type=document_type,
            import_id=import_id,
            file_name=file_name,
            content_type=content_type,
            added_at=added_at,
            quote_number=quote_number,
            valid_until=valid_until,
        )

        purchase_order_supplier_view_quote_document.additional_properties = d
        return purchase_order_supplier_view_quote_document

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
