from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.receipt_kind import ReceiptKind, check_receipt_kind
from ..models.receipt_source import ReceiptSource, check_receipt_source
from ..models.receipt_status import ReceiptStatus, check_receipt_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_chain import ApprovalChain
    from ..models.receipt_attachment import ReceiptAttachment
    from ..models.receipt_line import ReceiptLine
    from ..models.receipt_rejection import ReceiptRejection
    from ..models.receipt_return import ReceiptReturn
    from ..models.receipt_reversal import ReceiptReversal


T = TypeVar("T", bound="Receipt")


@_attrs_define
class Receipt:
    """
    Attributes:
        id (str):
        po_id (str | Unset):
        kind (ReceiptKind | Unset):
        status (ReceiptStatus | Unset):
        received_at (str | Unset):
        period_from (str | Unset):
        period_to (str | Unset):
        lines (list[ReceiptLine] | Unset):
        amount (float | Unset):
        currency (str | Unset):
        note (str | Unset):
        shipment_id (str | Unset):
        attachment (ReceiptAttachment | Unset):
        source (ReceiptSource | Unset):
        created_by (str | Unset):
        created_by_name (str | Unset):
        created_at (str | Unset):
        approved_by (str | Unset):
        approved_by_name (str | Unset):
        approved_at (str | Unset):
        reversal (ReceiptReversal | Unset):
        approval (ApprovalChain | Unset):
        approval_version (float | Unset):
        rejection (ReceiptRejection | Unset):
        returns (list[ReceiptReturn] | Unset):
    """

    id: str
    po_id: str | Unset = UNSET
    kind: ReceiptKind | Unset = UNSET
    status: ReceiptStatus | Unset = UNSET
    received_at: str | Unset = UNSET
    period_from: str | Unset = UNSET
    period_to: str | Unset = UNSET
    lines: list[ReceiptLine] | Unset = UNSET
    amount: float | Unset = UNSET
    currency: str | Unset = UNSET
    note: str | Unset = UNSET
    shipment_id: str | Unset = UNSET
    attachment: ReceiptAttachment | Unset = UNSET
    source: ReceiptSource | Unset = UNSET
    created_by: str | Unset = UNSET
    created_by_name: str | Unset = UNSET
    created_at: str | Unset = UNSET
    approved_by: str | Unset = UNSET
    approved_by_name: str | Unset = UNSET
    approved_at: str | Unset = UNSET
    reversal: ReceiptReversal | Unset = UNSET
    approval: ApprovalChain | Unset = UNSET
    approval_version: float | Unset = UNSET
    rejection: ReceiptRejection | Unset = UNSET
    returns: list[ReceiptReturn] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        po_id = self.po_id

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        received_at = self.received_at

        period_from = self.period_from

        period_to = self.period_to

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        amount = self.amount

        currency = self.currency

        note = self.note

        shipment_id = self.shipment_id

        attachment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attachment, Unset):
            attachment = self.attachment.to_dict()

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        created_by = self.created_by

        created_by_name = self.created_by_name

        created_at = self.created_at

        approved_by = self.approved_by

        approved_by_name = self.approved_by_name

        approved_at = self.approved_at

        reversal: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reversal, Unset):
            reversal = self.reversal.to_dict()

        approval: dict[str, Any] | Unset = UNSET
        if not isinstance(self.approval, Unset):
            approval = self.approval.to_dict()

        approval_version = self.approval_version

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
        if po_id is not UNSET:
            field_dict["poId"] = po_id
        if kind is not UNSET:
            field_dict["kind"] = kind
        if status is not UNSET:
            field_dict["status"] = status
        if received_at is not UNSET:
            field_dict["receivedAt"] = received_at
        if period_from is not UNSET:
            field_dict["periodFrom"] = period_from
        if period_to is not UNSET:
            field_dict["periodTo"] = period_to
        if lines is not UNSET:
            field_dict["lines"] = lines
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if note is not UNSET:
            field_dict["note"] = note
        if shipment_id is not UNSET:
            field_dict["shipmentId"] = shipment_id
        if attachment is not UNSET:
            field_dict["attachment"] = attachment
        if source is not UNSET:
            field_dict["source"] = source
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if created_by_name is not UNSET:
            field_dict["createdByName"] = created_by_name
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if approved_by is not UNSET:
            field_dict["approvedBy"] = approved_by
        if approved_by_name is not UNSET:
            field_dict["approvedByName"] = approved_by_name
        if approved_at is not UNSET:
            field_dict["approvedAt"] = approved_at
        if reversal is not UNSET:
            field_dict["reversal"] = reversal
        if approval is not UNSET:
            field_dict["approval"] = approval
        if approval_version is not UNSET:
            field_dict["approvalVersion"] = approval_version
        if rejection is not UNSET:
            field_dict["rejection"] = rejection
        if returns is not UNSET:
            field_dict["returns"] = returns

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_chain import ApprovalChain
        from ..models.receipt_attachment import ReceiptAttachment
        from ..models.receipt_line import ReceiptLine
        from ..models.receipt_rejection import ReceiptRejection
        from ..models.receipt_return import ReceiptReturn
        from ..models.receipt_reversal import ReceiptReversal

        d = dict(src_dict)
        id = d.pop("id")

        po_id = d.pop("poId", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: ReceiptKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_receipt_kind(_kind)

        _status = d.pop("status", UNSET)
        status: ReceiptStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_receipt_status(_status)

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

        amount = d.pop("amount", UNSET)

        currency = d.pop("currency", UNSET)

        note = d.pop("note", UNSET)

        shipment_id = d.pop("shipmentId", UNSET)

        _attachment = d.pop("attachment", UNSET)
        attachment: ReceiptAttachment | Unset
        if isinstance(_attachment, Unset):
            attachment = UNSET
        else:
            attachment = ReceiptAttachment.from_dict(_attachment)

        _source = d.pop("source", UNSET)
        source: ReceiptSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_receipt_source(_source)

        created_by = d.pop("createdBy", UNSET)

        created_by_name = d.pop("createdByName", UNSET)

        created_at = d.pop("createdAt", UNSET)

        approved_by = d.pop("approvedBy", UNSET)

        approved_by_name = d.pop("approvedByName", UNSET)

        approved_at = d.pop("approvedAt", UNSET)

        _reversal = d.pop("reversal", UNSET)
        reversal: ReceiptReversal | Unset
        if isinstance(_reversal, Unset):
            reversal = UNSET
        else:
            reversal = ReceiptReversal.from_dict(_reversal)

        _approval = d.pop("approval", UNSET)
        approval: ApprovalChain | Unset
        if isinstance(_approval, Unset):
            approval = UNSET
        else:
            approval = ApprovalChain.from_dict(_approval)

        approval_version = d.pop("approvalVersion", UNSET)

        _rejection = d.pop("rejection", UNSET)
        rejection: ReceiptRejection | Unset
        if isinstance(_rejection, Unset):
            rejection = UNSET
        else:
            rejection = ReceiptRejection.from_dict(_rejection)

        _returns = d.pop("returns", UNSET)
        returns: list[ReceiptReturn] | Unset = UNSET
        if _returns is not UNSET:
            returns = []
            for returns_item_data in _returns:
                returns_item = ReceiptReturn.from_dict(returns_item_data)

                returns.append(returns_item)

        receipt = cls(
            id=id,
            po_id=po_id,
            kind=kind,
            status=status,
            received_at=received_at,
            period_from=period_from,
            period_to=period_to,
            lines=lines,
            amount=amount,
            currency=currency,
            note=note,
            shipment_id=shipment_id,
            attachment=attachment,
            source=source,
            created_by=created_by,
            created_by_name=created_by_name,
            created_at=created_at,
            approved_by=approved_by,
            approved_by_name=approved_by_name,
            approved_at=approved_at,
            reversal=reversal,
            approval=approval,
            approval_version=approval_version,
            rejection=rejection,
            returns=returns,
        )

        receipt.additional_properties = d
        return receipt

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
