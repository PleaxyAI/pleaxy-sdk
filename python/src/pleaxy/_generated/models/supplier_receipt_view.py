from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.supplier_receipt_view_kind import (
    SupplierReceiptViewKind,
    check_supplier_receipt_view_kind,
)
from ..models.supplier_receipt_view_source import (
    SupplierReceiptViewSource,
    check_supplier_receipt_view_source,
)
from ..models.supplier_receipt_view_status import (
    SupplierReceiptViewStatus,
    check_supplier_receipt_view_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.receipt_attachment import ReceiptAttachment
    from ..models.receipt_line import ReceiptLine
    from ..models.supplier_receipt_view_rejection import SupplierReceiptViewRejection
    from ..models.supplier_receipt_view_returns_item import (
        SupplierReceiptViewReturnsItem,
    )
    from ..models.supplier_receipt_view_reversal import SupplierReceiptViewReversal


T = TypeVar("T", bound="SupplierReceiptView")


@_attrs_define
class SupplierReceiptView:
    """
    Attributes:
        id (str):
        status (SupplierReceiptViewStatus | Unset):
        created_at (str | Unset):
        amount (float | Unset):
        currency (str | Unset):
        source (SupplierReceiptViewSource | Unset):
        kind (SupplierReceiptViewKind | Unset):
        note (str | Unset):
        po_id (str | Unset):
        received_at (str | Unset):
        period_from (str | Unset):
        period_to (str | Unset):
        lines (list[ReceiptLine] | Unset):
        shipment_id (str | Unset):
        attachment (ReceiptAttachment | Unset):
        approved_at (str | Unset):
        reversal (SupplierReceiptViewReversal | Unset):
        rejection (SupplierReceiptViewRejection | Unset):
        returns (list[SupplierReceiptViewReturnsItem] | Unset):
    """

    id: str
    status: SupplierReceiptViewStatus | Unset = UNSET
    created_at: str | Unset = UNSET
    amount: float | Unset = UNSET
    currency: str | Unset = UNSET
    source: SupplierReceiptViewSource | Unset = UNSET
    kind: SupplierReceiptViewKind | Unset = UNSET
    note: str | Unset = UNSET
    po_id: str | Unset = UNSET
    received_at: str | Unset = UNSET
    period_from: str | Unset = UNSET
    period_to: str | Unset = UNSET
    lines: list[ReceiptLine] | Unset = UNSET
    shipment_id: str | Unset = UNSET
    attachment: ReceiptAttachment | Unset = UNSET
    approved_at: str | Unset = UNSET
    reversal: SupplierReceiptViewReversal | Unset = UNSET
    rejection: SupplierReceiptViewRejection | Unset = UNSET
    returns: list[SupplierReceiptViewReturnsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        created_at = self.created_at

        amount = self.amount

        currency = self.currency

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        note = self.note

        po_id = self.po_id

        received_at = self.received_at

        period_from = self.period_from

        period_to = self.period_to

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        shipment_id = self.shipment_id

        attachment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attachment, Unset):
            attachment = self.attachment.to_dict()

        approved_at = self.approved_at

        reversal: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reversal, Unset):
            reversal = self.reversal.to_dict()

        rejection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rejection, Unset):
            rejection = self.rejection.to_dict()

        returns: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.returns, Unset):
            returns = []
            for returns_item_data in self.returns:
                returns_item = returns_item_data.to_dict()
                returns.append(returns_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if status is not UNSET:
            field_dict["status"] = status
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if source is not UNSET:
            field_dict["source"] = source
        if kind is not UNSET:
            field_dict["kind"] = kind
        if note is not UNSET:
            field_dict["note"] = note
        if po_id is not UNSET:
            field_dict["poId"] = po_id
        if received_at is not UNSET:
            field_dict["receivedAt"] = received_at
        if period_from is not UNSET:
            field_dict["periodFrom"] = period_from
        if period_to is not UNSET:
            field_dict["periodTo"] = period_to
        if lines is not UNSET:
            field_dict["lines"] = lines
        if shipment_id is not UNSET:
            field_dict["shipmentId"] = shipment_id
        if attachment is not UNSET:
            field_dict["attachment"] = attachment
        if approved_at is not UNSET:
            field_dict["approvedAt"] = approved_at
        if reversal is not UNSET:
            field_dict["reversal"] = reversal
        if rejection is not UNSET:
            field_dict["rejection"] = rejection
        if returns is not UNSET:
            field_dict["returns"] = returns

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.receipt_attachment import ReceiptAttachment
        from ..models.receipt_line import ReceiptLine
        from ..models.supplier_receipt_view_rejection import (
            SupplierReceiptViewRejection,
        )
        from ..models.supplier_receipt_view_returns_item import (
            SupplierReceiptViewReturnsItem,
        )
        from ..models.supplier_receipt_view_reversal import SupplierReceiptViewReversal

        d = dict(src_dict)
        id = d.pop("id")

        _status = d.pop("status", UNSET)
        status: SupplierReceiptViewStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_supplier_receipt_view_status(_status)

        created_at = d.pop("createdAt", UNSET)

        amount = d.pop("amount", UNSET)

        currency = d.pop("currency", UNSET)

        _source = d.pop("source", UNSET)
        source: SupplierReceiptViewSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_supplier_receipt_view_source(_source)

        _kind = d.pop("kind", UNSET)
        kind: SupplierReceiptViewKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_supplier_receipt_view_kind(_kind)

        note = d.pop("note", UNSET)

        po_id = d.pop("poId", UNSET)

        received_at = d.pop("receivedAt", UNSET)

        period_from = d.pop("periodFrom", UNSET)

        period_to = d.pop("periodTo", UNSET)

        _lines = d.pop("lines", UNSET)
        lines: list[ReceiptLine] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = ReceiptLine.from_dict(lines_item_data)

                lines.append(lines_item)

        shipment_id = d.pop("shipmentId", UNSET)

        _attachment = d.pop("attachment", UNSET)
        attachment: ReceiptAttachment | Unset
        if isinstance(_attachment, Unset):
            attachment = UNSET
        else:
            attachment = ReceiptAttachment.from_dict(_attachment)

        approved_at = d.pop("approvedAt", UNSET)

        _reversal = d.pop("reversal", UNSET)
        reversal: SupplierReceiptViewReversal | Unset
        if isinstance(_reversal, Unset):
            reversal = UNSET
        else:
            reversal = SupplierReceiptViewReversal.from_dict(_reversal)

        _rejection = d.pop("rejection", UNSET)
        rejection: SupplierReceiptViewRejection | Unset
        if isinstance(_rejection, Unset):
            rejection = UNSET
        else:
            rejection = SupplierReceiptViewRejection.from_dict(_rejection)

        _returns = d.pop("returns", UNSET)
        returns: list[SupplierReceiptViewReturnsItem] | Unset = UNSET
        if _returns is not UNSET:
            returns = []
            for returns_item_data in _returns:
                returns_item = SupplierReceiptViewReturnsItem.from_dict(
                    returns_item_data
                )

                returns.append(returns_item)

        supplier_receipt_view = cls(
            id=id,
            status=status,
            created_at=created_at,
            amount=amount,
            currency=currency,
            source=source,
            kind=kind,
            note=note,
            po_id=po_id,
            received_at=received_at,
            period_from=period_from,
            period_to=period_to,
            lines=lines,
            shipment_id=shipment_id,
            attachment=attachment,
            approved_at=approved_at,
            reversal=reversal,
            rejection=rejection,
            returns=returns,
        )

        supplier_receipt_view.additional_properties = d
        return supplier_receipt_view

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
