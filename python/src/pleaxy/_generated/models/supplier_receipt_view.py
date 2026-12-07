from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
        status (Union[Unset, SupplierReceiptViewStatus]):
        created_at (Union[Unset, str]):
        amount (Union[Unset, float]):
        currency (Union[Unset, str]):
        source (Union[Unset, SupplierReceiptViewSource]):
        kind (Union[Unset, SupplierReceiptViewKind]):
        note (Union[Unset, str]):
        po_id (Union[Unset, str]):
        received_at (Union[Unset, str]):
        period_from (Union[Unset, str]):
        period_to (Union[Unset, str]):
        lines (Union[Unset, List['ReceiptLine']]):
        shipment_id (Union[Unset, str]):
        attachment (Union[Unset, ReceiptAttachment]):
        approved_at (Union[Unset, str]):
        reversal (Union[Unset, SupplierReceiptViewReversal]):
        rejection (Union[Unset, SupplierReceiptViewRejection]):
        returns (Union[Unset, List['SupplierReceiptViewReturnsItem']]):
    """

    id: str
    status: Union[Unset, SupplierReceiptViewStatus] = UNSET
    created_at: Union[Unset, str] = UNSET
    amount: Union[Unset, float] = UNSET
    currency: Union[Unset, str] = UNSET
    source: Union[Unset, SupplierReceiptViewSource] = UNSET
    kind: Union[Unset, SupplierReceiptViewKind] = UNSET
    note: Union[Unset, str] = UNSET
    po_id: Union[Unset, str] = UNSET
    received_at: Union[Unset, str] = UNSET
    period_from: Union[Unset, str] = UNSET
    period_to: Union[Unset, str] = UNSET
    lines: Union[Unset, List["ReceiptLine"]] = UNSET
    shipment_id: Union[Unset, str] = UNSET
    attachment: Union[Unset, "ReceiptAttachment"] = UNSET
    approved_at: Union[Unset, str] = UNSET
    reversal: Union[Unset, "SupplierReceiptViewReversal"] = UNSET
    rejection: Union[Unset, "SupplierReceiptViewRejection"] = UNSET
    returns: Union[Unset, List["SupplierReceiptViewReturnsItem"]] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        id = self.id

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        created_at = self.created_at

        amount = self.amount

        currency = self.currency

        source: Union[Unset, str] = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        kind: Union[Unset, str] = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        note = self.note

        po_id = self.po_id

        received_at = self.received_at

        period_from = self.period_from

        period_to = self.period_to

        lines: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        shipment_id = self.shipment_id

        attachment: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.attachment, Unset):
            attachment = self.attachment.to_dict()

        approved_at = self.approved_at

        reversal: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.reversal, Unset):
            reversal = self.reversal.to_dict()

        rejection: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.rejection, Unset):
            rejection = self.rejection.to_dict()

        returns: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.returns, Unset):
            returns = []
            for returns_item_data in self.returns:
                returns_item = returns_item_data.to_dict()
                returns.append(returns_item)

        field_dict: Dict[str, Any] = {}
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
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.receipt_attachment import ReceiptAttachment
        from ..models.receipt_line import ReceiptLine
        from ..models.supplier_receipt_view_rejection import (
            SupplierReceiptViewRejection,
        )
        from ..models.supplier_receipt_view_returns_item import (
            SupplierReceiptViewReturnsItem,
        )
        from ..models.supplier_receipt_view_reversal import SupplierReceiptViewReversal

        d = src_dict.copy()
        id = d.pop("id")

        _status = d.pop("status", UNSET)
        status: Union[Unset, SupplierReceiptViewStatus]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_supplier_receipt_view_status(_status)

        created_at = d.pop("createdAt", UNSET)

        amount = d.pop("amount", UNSET)

        currency = d.pop("currency", UNSET)

        _source = d.pop("source", UNSET)
        source: Union[Unset, SupplierReceiptViewSource]
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_supplier_receipt_view_source(_source)

        _kind = d.pop("kind", UNSET)
        kind: Union[Unset, SupplierReceiptViewKind]
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_supplier_receipt_view_kind(_kind)

        note = d.pop("note", UNSET)

        po_id = d.pop("poId", UNSET)

        received_at = d.pop("receivedAt", UNSET)

        period_from = d.pop("periodFrom", UNSET)

        period_to = d.pop("periodTo", UNSET)

        lines = []
        _lines = d.pop("lines", UNSET)
        for lines_item_data in _lines or []:
            lines_item = ReceiptLine.from_dict(lines_item_data)

            lines.append(lines_item)

        shipment_id = d.pop("shipmentId", UNSET)

        _attachment = d.pop("attachment", UNSET)
        attachment: Union[Unset, ReceiptAttachment]
        if isinstance(_attachment, Unset):
            attachment = UNSET
        else:
            attachment = ReceiptAttachment.from_dict(_attachment)

        approved_at = d.pop("approvedAt", UNSET)

        _reversal = d.pop("reversal", UNSET)
        reversal: Union[Unset, SupplierReceiptViewReversal]
        if isinstance(_reversal, Unset):
            reversal = UNSET
        else:
            reversal = SupplierReceiptViewReversal.from_dict(_reversal)

        _rejection = d.pop("rejection", UNSET)
        rejection: Union[Unset, SupplierReceiptViewRejection]
        if isinstance(_rejection, Unset):
            rejection = UNSET
        else:
            rejection = SupplierReceiptViewRejection.from_dict(_rejection)

        returns = []
        _returns = d.pop("returns", UNSET)
        for returns_item_data in _returns or []:
            returns_item = SupplierReceiptViewReturnsItem.from_dict(returns_item_data)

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
    def additional_keys(self) -> List[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
