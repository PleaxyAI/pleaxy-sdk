from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.receipt_attachment_input import ReceiptAttachmentInput
    from ..models.receipt_line_input import ReceiptLineInput


T = TypeVar("T", bound="CreateReceiptInput")


@_attrs_define
class CreateReceiptInput:
    """
    Attributes:
        received_at (str): The day the goods arrived or the work was done up to (YYYY-MM-DD), in the workspace's time
            zone. Not in the future.
        lines (List['ReceiptLineInput']): What was received, per PO line. Goods and service lines go on separate
            receipts.
        period_from (Union[Unset, str]): For work: the period it covers, from (YYYY-MM-DD).
        period_to (Union[Unset, str]): For work: the period it covers, to (YYYY-MM-DD).
        note (Union[Unset, str]): A note, e.g. what the timesheet covers.
        shipment_id (Union[Unset, str]): Goods receipts only: the supplier's shipment this receipt is for (a ship notice
            on the order).
        attachment (Union[Unset, ReceiptAttachmentInput]):
    """

    received_at: str
    lines: List["ReceiptLineInput"]
    period_from: Union[Unset, str] = UNSET
    period_to: Union[Unset, str] = UNSET
    note: Union[Unset, str] = UNSET
    shipment_id: Union[Unset, str] = UNSET
    attachment: Union[Unset, "ReceiptAttachmentInput"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        received_at = self.received_at

        lines = []
        for lines_item_data in self.lines:
            lines_item = lines_item_data.to_dict()
            lines.append(lines_item)

        period_from = self.period_from

        period_to = self.period_to

        note = self.note

        shipment_id = self.shipment_id

        attachment: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.attachment, Unset):
            attachment = self.attachment.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "receivedAt": received_at,
                "lines": lines,
            }
        )
        if period_from is not UNSET:
            field_dict["periodFrom"] = period_from
        if period_to is not UNSET:
            field_dict["periodTo"] = period_to
        if note is not UNSET:
            field_dict["note"] = note
        if shipment_id is not UNSET:
            field_dict["shipmentId"] = shipment_id
        if attachment is not UNSET:
            field_dict["attachment"] = attachment

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.receipt_attachment_input import ReceiptAttachmentInput
        from ..models.receipt_line_input import ReceiptLineInput

        d = src_dict.copy()
        received_at = d.pop("receivedAt")

        lines = []
        _lines = d.pop("lines")
        for lines_item_data in _lines:
            lines_item = ReceiptLineInput.from_dict(lines_item_data)

            lines.append(lines_item)

        period_from = d.pop("periodFrom", UNSET)

        period_to = d.pop("periodTo", UNSET)

        note = d.pop("note", UNSET)

        shipment_id = d.pop("shipmentId", UNSET)

        _attachment = d.pop("attachment", UNSET)
        attachment: Union[Unset, ReceiptAttachmentInput]
        if isinstance(_attachment, Unset):
            attachment = UNSET
        else:
            attachment = ReceiptAttachmentInput.from_dict(_attachment)

        create_receipt_input = cls(
            received_at=received_at,
            lines=lines,
            period_from=period_from,
            period_to=period_to,
            note=note,
            shipment_id=shipment_id,
            attachment=attachment,
        )

        create_receipt_input.additional_properties = d
        return create_receipt_input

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
