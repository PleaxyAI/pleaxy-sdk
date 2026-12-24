from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_counterparty import InvoiceCounterparty


T = TypeVar("T", bound="ListInvoiceCounterpartiesResult")


@_attrs_define
class ListInvoiceCounterpartiesResult:
    """
    Attributes:
        counterparties (list[InvoiceCounterparty] | Unset):
    """

    counterparties: list[InvoiceCounterparty] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        counterparties: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.counterparties, Unset):
            counterparties = []
            for counterparties_item_data in self.counterparties:
                counterparties_item = counterparties_item_data.to_dict()
                counterparties.append(counterparties_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if counterparties is not UNSET:
            field_dict["counterparties"] = counterparties

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.invoice_counterparty import InvoiceCounterparty

        d = dict(src_dict)
        _counterparties = d.pop("counterparties", UNSET)
        counterparties: list[InvoiceCounterparty] | Unset = UNSET
        if _counterparties is not UNSET:
            counterparties = []
            for counterparties_item_data in _counterparties:
                counterparties_item = InvoiceCounterparty.from_dict(
                    counterparties_item_data
                )

                counterparties.append(counterparties_item)

        list_invoice_counterparties_result = cls(
            counterparties=counterparties,
        )

        list_invoice_counterparties_result.additional_properties = d
        return list_invoice_counterparties_result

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
