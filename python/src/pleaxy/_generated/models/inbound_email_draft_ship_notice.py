from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.inbound_email_draft_ship_notice_status import (
    InboundEmailDraftShipNoticeStatus,
    check_inbound_email_draft_ship_notice_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ship_notice_line import ShipNoticeLine


T = TypeVar("T", bound="InboundEmailDraftShipNotice")


@_attrs_define
class InboundEmailDraftShipNotice:
    """
    Attributes:
        shipment_id (str | Unset):
        status (InboundEmailDraftShipNoticeStatus | Unset):
        shipment_date (str | Unset):
        delivery_date (str | Unset):
        carrier (str | Unset):
        tracking_number (str | Unset):
        tracking_url (str | Unset):
        note (str | Unset):
        lines (list[ShipNoticeLine] | Unset):
    """

    shipment_id: str | Unset = UNSET
    status: InboundEmailDraftShipNoticeStatus | Unset = UNSET
    shipment_date: str | Unset = UNSET
    delivery_date: str | Unset = UNSET
    carrier: str | Unset = UNSET
    tracking_number: str | Unset = UNSET
    tracking_url: str | Unset = UNSET
    note: str | Unset = UNSET
    lines: list[ShipNoticeLine] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        shipment_id = self.shipment_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        shipment_date = self.shipment_date

        delivery_date = self.delivery_date

        carrier = self.carrier

        tracking_number = self.tracking_number

        tracking_url = self.tracking_url

        note = self.note

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if shipment_id is not UNSET:
            field_dict["shipmentId"] = shipment_id
        if status is not UNSET:
            field_dict["status"] = status
        if shipment_date is not UNSET:
            field_dict["shipmentDate"] = shipment_date
        if delivery_date is not UNSET:
            field_dict["deliveryDate"] = delivery_date
        if carrier is not UNSET:
            field_dict["carrier"] = carrier
        if tracking_number is not UNSET:
            field_dict["trackingNumber"] = tracking_number
        if tracking_url is not UNSET:
            field_dict["trackingUrl"] = tracking_url
        if note is not UNSET:
            field_dict["note"] = note
        if lines is not UNSET:
            field_dict["lines"] = lines

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ship_notice_line import ShipNoticeLine

        d = dict(src_dict)
        shipment_id = d.pop("shipmentId", UNSET)

        _status = d.pop("status", UNSET)
        status: InboundEmailDraftShipNoticeStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_inbound_email_draft_ship_notice_status(_status)

        shipment_date = d.pop("shipmentDate", UNSET)

        delivery_date = d.pop("deliveryDate", UNSET)

        carrier = d.pop("carrier", UNSET)

        tracking_number = d.pop("trackingNumber", UNSET)

        tracking_url = d.pop("trackingUrl", UNSET)

        note = d.pop("note", UNSET)

        _lines = d.pop("lines", UNSET)
        lines: list[ShipNoticeLine] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = ShipNoticeLine.from_dict(lines_item_data)

                lines.append(lines_item)

        inbound_email_draft_ship_notice = cls(
            shipment_id=shipment_id,
            status=status,
            shipment_date=shipment_date,
            delivery_date=delivery_date,
            carrier=carrier,
            tracking_number=tracking_number,
            tracking_url=tracking_url,
            note=note,
            lines=lines,
        )

        inbound_email_draft_ship_notice.additional_properties = d
        return inbound_email_draft_ship_notice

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
