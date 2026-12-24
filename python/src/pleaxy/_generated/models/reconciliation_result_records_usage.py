from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.reconciliation_result_records_usage_source import (
    ReconciliationResultRecordsUsageSource,
    check_reconciliation_result_records_usage_source,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.reconciliation_result_records_usage_periods_item import (
        ReconciliationResultRecordsUsagePeriodsItem,
    )


T = TypeVar("T", bound="ReconciliationResultRecordsUsage")


@_attrs_define
class ReconciliationResultRecordsUsage:
    """
    Attributes:
        source (ReconciliationResultRecordsUsageSource | Unset):
        amount (str | Unset):
        currency (str | Unset):
        periods (list[ReconciliationResultRecordsUsagePeriodsItem] | Unset):
    """

    source: ReconciliationResultRecordsUsageSource | Unset = UNSET
    amount: str | Unset = UNSET
    currency: str | Unset = UNSET
    periods: list[ReconciliationResultRecordsUsagePeriodsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        amount = self.amount

        currency = self.currency

        periods: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.periods, Unset):
            periods = []
            for periods_item_data in self.periods:
                periods_item = periods_item_data.to_dict()
                periods.append(periods_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source is not UNSET:
            field_dict["source"] = source
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if periods is not UNSET:
            field_dict["periods"] = periods

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.reconciliation_result_records_usage_periods_item import (
            ReconciliationResultRecordsUsagePeriodsItem,
        )

        d = dict(src_dict)
        _source = d.pop("source", UNSET)
        source: ReconciliationResultRecordsUsageSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_reconciliation_result_records_usage_source(_source)

        amount = d.pop("amount", UNSET)

        currency = d.pop("currency", UNSET)

        _periods = d.pop("periods", UNSET)
        periods: list[ReconciliationResultRecordsUsagePeriodsItem] | Unset = UNSET
        if _periods is not UNSET:
            periods = []
            for periods_item_data in _periods:
                periods_item = ReconciliationResultRecordsUsagePeriodsItem.from_dict(
                    periods_item_data
                )

                periods.append(periods_item)

        reconciliation_result_records_usage = cls(
            source=source,
            amount=amount,
            currency=currency,
            periods=periods,
        )

        reconciliation_result_records_usage.additional_properties = d
        return reconciliation_result_records_usage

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
