from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.reconciliation_result_records_order import (
        ReconciliationResultRecordsOrder,
    )
    from ..models.reconciliation_result_records_price_agreement import (
        ReconciliationResultRecordsPriceAgreement,
    )
    from ..models.reconciliation_result_records_usage import (
        ReconciliationResultRecordsUsage,
    )


T = TypeVar("T", bound="ReconciliationResultRecords")


@_attrs_define
class ReconciliationResultRecords:
    """
    Attributes:
        order (ReconciliationResultRecordsOrder | Unset):
        price_agreement (ReconciliationResultRecordsPriceAgreement | Unset):
        usage (ReconciliationResultRecordsUsage | Unset):
    """

    order: ReconciliationResultRecordsOrder | Unset = UNSET
    price_agreement: ReconciliationResultRecordsPriceAgreement | Unset = UNSET
    usage: ReconciliationResultRecordsUsage | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        order: dict[str, Any] | Unset = UNSET
        if not isinstance(self.order, Unset):
            order = self.order.to_dict()

        price_agreement: dict[str, Any] | Unset = UNSET
        if not isinstance(self.price_agreement, Unset):
            price_agreement = self.price_agreement.to_dict()

        usage: dict[str, Any] | Unset = UNSET
        if not isinstance(self.usage, Unset):
            usage = self.usage.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if order is not UNSET:
            field_dict["order"] = order
        if price_agreement is not UNSET:
            field_dict["price_agreement"] = price_agreement
        if usage is not UNSET:
            field_dict["usage"] = usage

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.reconciliation_result_records_order import (
            ReconciliationResultRecordsOrder,
        )
        from ..models.reconciliation_result_records_price_agreement import (
            ReconciliationResultRecordsPriceAgreement,
        )
        from ..models.reconciliation_result_records_usage import (
            ReconciliationResultRecordsUsage,
        )

        d = dict(src_dict)
        _order = d.pop("order", UNSET)
        order: ReconciliationResultRecordsOrder | Unset
        if isinstance(_order, Unset):
            order = UNSET
        else:
            order = ReconciliationResultRecordsOrder.from_dict(_order)

        _price_agreement = d.pop("price_agreement", UNSET)
        price_agreement: ReconciliationResultRecordsPriceAgreement | Unset
        if isinstance(_price_agreement, Unset):
            price_agreement = UNSET
        else:
            price_agreement = ReconciliationResultRecordsPriceAgreement.from_dict(
                _price_agreement
            )

        _usage = d.pop("usage", UNSET)
        usage: ReconciliationResultRecordsUsage | Unset
        if isinstance(_usage, Unset):
            usage = UNSET
        else:
            usage = ReconciliationResultRecordsUsage.from_dict(_usage)

        reconciliation_result_records = cls(
            order=order,
            price_agreement=price_agreement,
            usage=usage,
        )

        reconciliation_result_records.additional_properties = d
        return reconciliation_result_records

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
