from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.receipt_reading_document_type import (
    ReceiptReadingDocumentType,
    check_receipt_reading_document_type,
)
from ..models.receipt_reading_kind import ReceiptReadingKind, check_receipt_reading_kind
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.read_delivered_line import ReadDeliveredLine
    from ..models.receipt_reading_delivered_on import ReceiptReadingDeliveredOn
    from ..models.receipt_reading_document_number import ReceiptReadingDocumentNumber
    from ..models.receipt_reading_order_reference import ReceiptReadingOrderReference
    from ..models.receipt_reading_period_from import ReceiptReadingPeriodFrom
    from ..models.receipt_reading_period_to import ReceiptReadingPeriodTo
    from ..models.receipt_reading_signed_by import ReceiptReadingSignedBy
    from ..models.receipt_reading_supplier_name import ReceiptReadingSupplierName
    from ..models.receipt_reading_warning_messages_item import (
        ReceiptReadingWarningMessagesItem,
    )
    from ..models.receipt_suggestion import ReceiptSuggestion


T = TypeVar("T", bound="ReceiptReading")


@_attrs_define
class ReceiptReading:
    """
    Attributes:
        document_type (ReceiptReadingDocumentType | Unset):
        supplier_name (ReceiptReadingSupplierName | Unset):
        document_number (ReceiptReadingDocumentNumber | Unset):
        order_reference (ReceiptReadingOrderReference | Unset):
        delivered_on (ReceiptReadingDeliveredOn | Unset):
        period_from (ReceiptReadingPeriodFrom | Unset):
        period_to (ReceiptReadingPeriodTo | Unset):
        signed_by (ReceiptReadingSignedBy | Unset):
        lines (list[ReadDeliveredLine] | Unset):
        kind (ReceiptReadingKind | Unset):
        suggestion (list[ReceiptSuggestion] | Unset):
        warnings (list[str] | Unset):
        warning_messages (list[ReceiptReadingWarningMessagesItem] | Unset):
    """

    document_type: ReceiptReadingDocumentType | Unset = UNSET
    supplier_name: ReceiptReadingSupplierName | Unset = UNSET
    document_number: ReceiptReadingDocumentNumber | Unset = UNSET
    order_reference: ReceiptReadingOrderReference | Unset = UNSET
    delivered_on: ReceiptReadingDeliveredOn | Unset = UNSET
    period_from: ReceiptReadingPeriodFrom | Unset = UNSET
    period_to: ReceiptReadingPeriodTo | Unset = UNSET
    signed_by: ReceiptReadingSignedBy | Unset = UNSET
    lines: list[ReadDeliveredLine] | Unset = UNSET
    kind: ReceiptReadingKind | Unset = UNSET
    suggestion: list[ReceiptSuggestion] | Unset = UNSET
    warnings: list[str] | Unset = UNSET
    warning_messages: list[ReceiptReadingWarningMessagesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        document_type: str | Unset = UNSET
        if not isinstance(self.document_type, Unset):
            document_type = self.document_type

        supplier_name: dict[str, Any] | Unset = UNSET
        if not isinstance(self.supplier_name, Unset):
            supplier_name = self.supplier_name.to_dict()

        document_number: dict[str, Any] | Unset = UNSET
        if not isinstance(self.document_number, Unset):
            document_number = self.document_number.to_dict()

        order_reference: dict[str, Any] | Unset = UNSET
        if not isinstance(self.order_reference, Unset):
            order_reference = self.order_reference.to_dict()

        delivered_on: dict[str, Any] | Unset = UNSET
        if not isinstance(self.delivered_on, Unset):
            delivered_on = self.delivered_on.to_dict()

        period_from: dict[str, Any] | Unset = UNSET
        if not isinstance(self.period_from, Unset):
            period_from = self.period_from.to_dict()

        period_to: dict[str, Any] | Unset = UNSET
        if not isinstance(self.period_to, Unset):
            period_to = self.period_to.to_dict()

        signed_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.signed_by, Unset):
            signed_by = self.signed_by.to_dict()

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        suggestion: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.suggestion, Unset):
            suggestion = []
            for suggestion_item_data in self.suggestion:
                suggestion_item = suggestion_item_data.to_dict()
                suggestion.append(suggestion_item)

        warnings: list[str] | Unset = UNSET
        if not isinstance(self.warnings, Unset):
            warnings = self.warnings

        warning_messages: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.warning_messages, Unset):
            warning_messages = []
            for warning_messages_item_data in self.warning_messages:
                warning_messages_item = warning_messages_item_data.to_dict()
                warning_messages.append(warning_messages_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if document_type is not UNSET:
            field_dict["documentType"] = document_type
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name
        if document_number is not UNSET:
            field_dict["documentNumber"] = document_number
        if order_reference is not UNSET:
            field_dict["orderReference"] = order_reference
        if delivered_on is not UNSET:
            field_dict["deliveredOn"] = delivered_on
        if period_from is not UNSET:
            field_dict["periodFrom"] = period_from
        if period_to is not UNSET:
            field_dict["periodTo"] = period_to
        if signed_by is not UNSET:
            field_dict["signedBy"] = signed_by
        if lines is not UNSET:
            field_dict["lines"] = lines
        if kind is not UNSET:
            field_dict["kind"] = kind
        if suggestion is not UNSET:
            field_dict["suggestion"] = suggestion
        if warnings is not UNSET:
            field_dict["warnings"] = warnings
        if warning_messages is not UNSET:
            field_dict["warningMessages"] = warning_messages

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.read_delivered_line import ReadDeliveredLine
        from ..models.receipt_reading_delivered_on import ReceiptReadingDeliveredOn
        from ..models.receipt_reading_document_number import (
            ReceiptReadingDocumentNumber,
        )
        from ..models.receipt_reading_order_reference import (
            ReceiptReadingOrderReference,
        )
        from ..models.receipt_reading_period_from import ReceiptReadingPeriodFrom
        from ..models.receipt_reading_period_to import ReceiptReadingPeriodTo
        from ..models.receipt_reading_signed_by import ReceiptReadingSignedBy
        from ..models.receipt_reading_supplier_name import ReceiptReadingSupplierName
        from ..models.receipt_reading_warning_messages_item import (
            ReceiptReadingWarningMessagesItem,
        )
        from ..models.receipt_suggestion import ReceiptSuggestion

        d = dict(src_dict)
        _document_type = d.pop("documentType", UNSET)
        document_type: ReceiptReadingDocumentType | Unset
        if isinstance(_document_type, Unset):
            document_type = UNSET
        else:
            document_type = check_receipt_reading_document_type(_document_type)

        _supplier_name = d.pop("supplierName", UNSET)
        supplier_name: ReceiptReadingSupplierName | Unset
        if isinstance(_supplier_name, Unset):
            supplier_name = UNSET
        else:
            supplier_name = ReceiptReadingSupplierName.from_dict(_supplier_name)

        _document_number = d.pop("documentNumber", UNSET)
        document_number: ReceiptReadingDocumentNumber | Unset
        if isinstance(_document_number, Unset):
            document_number = UNSET
        else:
            document_number = ReceiptReadingDocumentNumber.from_dict(_document_number)

        _order_reference = d.pop("orderReference", UNSET)
        order_reference: ReceiptReadingOrderReference | Unset
        if isinstance(_order_reference, Unset):
            order_reference = UNSET
        else:
            order_reference = ReceiptReadingOrderReference.from_dict(_order_reference)

        _delivered_on = d.pop("deliveredOn", UNSET)
        delivered_on: ReceiptReadingDeliveredOn | Unset
        if isinstance(_delivered_on, Unset):
            delivered_on = UNSET
        else:
            delivered_on = ReceiptReadingDeliveredOn.from_dict(_delivered_on)

        _period_from = d.pop("periodFrom", UNSET)
        period_from: ReceiptReadingPeriodFrom | Unset
        if isinstance(_period_from, Unset):
            period_from = UNSET
        else:
            period_from = ReceiptReadingPeriodFrom.from_dict(_period_from)

        _period_to = d.pop("periodTo", UNSET)
        period_to: ReceiptReadingPeriodTo | Unset
        if isinstance(_period_to, Unset):
            period_to = UNSET
        else:
            period_to = ReceiptReadingPeriodTo.from_dict(_period_to)

        _signed_by = d.pop("signedBy", UNSET)
        signed_by: ReceiptReadingSignedBy | Unset
        if isinstance(_signed_by, Unset):
            signed_by = UNSET
        else:
            signed_by = ReceiptReadingSignedBy.from_dict(_signed_by)

        _lines = d.pop("lines", UNSET)
        lines: list[ReadDeliveredLine] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = ReadDeliveredLine.from_dict(lines_item_data)

                lines.append(lines_item)

        _kind = d.pop("kind", UNSET)
        kind: ReceiptReadingKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_receipt_reading_kind(_kind)

        _suggestion = d.pop("suggestion", UNSET)
        suggestion: list[ReceiptSuggestion] | Unset = UNSET
        if _suggestion is not UNSET:
            suggestion = []
            for suggestion_item_data in _suggestion:
                suggestion_item = ReceiptSuggestion.from_dict(suggestion_item_data)

                suggestion.append(suggestion_item)

        warnings = cast(list[str], d.pop("warnings", UNSET))

        _warning_messages = d.pop("warningMessages", UNSET)
        warning_messages: list[ReceiptReadingWarningMessagesItem] | Unset = UNSET
        if _warning_messages is not UNSET:
            warning_messages = []
            for warning_messages_item_data in _warning_messages:
                warning_messages_item = ReceiptReadingWarningMessagesItem.from_dict(
                    warning_messages_item_data
                )

                warning_messages.append(warning_messages_item)

        receipt_reading = cls(
            document_type=document_type,
            supplier_name=supplier_name,
            document_number=document_number,
            order_reference=order_reference,
            delivered_on=delivered_on,
            period_from=period_from,
            period_to=period_to,
            signed_by=signed_by,
            lines=lines,
            kind=kind,
            suggestion=suggestion,
            warnings=warnings,
            warning_messages=warning_messages,
        )

        receipt_reading.additional_properties = d
        return receipt_reading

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
