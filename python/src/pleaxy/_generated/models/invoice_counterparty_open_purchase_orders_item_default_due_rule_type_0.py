from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invoice_counterparty_open_purchase_orders_item_default_due_rule_type_0_from import (
    InvoiceCounterpartyOpenPurchaseOrdersItemDefaultDueRuleType0From,
    check_invoice_counterparty_open_purchase_orders_item_default_due_rule_type_0_from,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="InvoiceCounterpartyOpenPurchaseOrdersItemDefaultDueRuleType0")


@_attrs_define
class InvoiceCounterpartyOpenPurchaseOrdersItemDefaultDueRuleType0:
    """
    Attributes:
        from_ (InvoiceCounterpartyOpenPurchaseOrdersItemDefaultDueRuleType0From | Unset):
        days (float | Unset):
    """

    from_: InvoiceCounterpartyOpenPurchaseOrdersItemDefaultDueRuleType0From | Unset = (
        UNSET
    )
    days: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_

        days = self.days

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if from_ is not UNSET:
            field_dict["from"] = from_
        if days is not UNSET:
            field_dict["days"] = days

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _from_ = d.pop("from", UNSET)
        from_: InvoiceCounterpartyOpenPurchaseOrdersItemDefaultDueRuleType0From | Unset
        if isinstance(_from_, Unset):
            from_ = UNSET
        else:
            from_ = check_invoice_counterparty_open_purchase_orders_item_default_due_rule_type_0_from(
                _from_
            )

        days = d.pop("days", UNSET)

        invoice_counterparty_open_purchase_orders_item_default_due_rule_type_0 = cls(
            from_=from_,
            days=days,
        )

        invoice_counterparty_open_purchase_orders_item_default_due_rule_type_0.additional_properties = d
        return invoice_counterparty_open_purchase_orders_item_default_due_rule_type_0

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
