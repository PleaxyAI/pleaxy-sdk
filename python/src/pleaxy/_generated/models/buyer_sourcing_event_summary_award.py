from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.buyer_sourcing_event_summary_award_order import (
    BuyerSourcingEventSummaryAwardOrder,
    check_buyer_sourcing_event_summary_award_order,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="BuyerSourcingEventSummaryAward")


@_attrs_define
class BuyerSourcingEventSummaryAward:
    """
    Attributes:
        supplier_name (str | Unset):
        currency (str | Unset):
        order (BuyerSourcingEventSummaryAwardOrder | Unset):
        po_id (str | Unset):
        total (float | Unset):
    """

    supplier_name: str | Unset = UNSET
    currency: str | Unset = UNSET
    order: BuyerSourcingEventSummaryAwardOrder | Unset = UNSET
    po_id: str | Unset = UNSET
    total: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        supplier_name = self.supplier_name

        currency = self.currency

        order: str | Unset = UNSET
        if not isinstance(self.order, Unset):
            order = self.order

        po_id = self.po_id

        total = self.total

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name
        if currency is not UNSET:
            field_dict["currency"] = currency
        if order is not UNSET:
            field_dict["order"] = order
        if po_id is not UNSET:
            field_dict["poId"] = po_id
        if total is not UNSET:
            field_dict["total"] = total

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        supplier_name = d.pop("supplierName", UNSET)

        currency = d.pop("currency", UNSET)

        _order = d.pop("order", UNSET)
        order: BuyerSourcingEventSummaryAwardOrder | Unset
        if isinstance(_order, Unset):
            order = UNSET
        else:
            order = check_buyer_sourcing_event_summary_award_order(_order)

        po_id = d.pop("poId", UNSET)

        total = d.pop("total", UNSET)

        buyer_sourcing_event_summary_award = cls(
            supplier_name=supplier_name,
            currency=currency,
            order=order,
            po_id=po_id,
            total=total,
        )

        buyer_sourcing_event_summary_award.additional_properties = d
        return buyer_sourcing_event_summary_award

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
