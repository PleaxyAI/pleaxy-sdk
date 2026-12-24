from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_meter_quantity import AiMeterQuantity


T = TypeVar("T", bound="AiSpendUnattributed")


@_attrs_define
class AiSpendUnattributed:
    """
    Attributes:
        currency (str | Unset):
        month_to_date (float | Unset):
        forecast (float | Unset):
        last_month (float | Unset):
        change_pct (float | Unset):
        quantities (list[AiMeterQuantity] | Unset):
    """

    currency: str | Unset = UNSET
    month_to_date: float | Unset = UNSET
    forecast: float | Unset = UNSET
    last_month: float | Unset = UNSET
    change_pct: float | Unset = UNSET
    quantities: list[AiMeterQuantity] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        month_to_date = self.month_to_date

        forecast = self.forecast

        last_month = self.last_month

        change_pct = self.change_pct

        quantities: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.quantities, Unset):
            quantities = []
            for quantities_item_data in self.quantities:
                quantities_item = quantities_item_data.to_dict()
                quantities.append(quantities_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if currency is not UNSET:
            field_dict["currency"] = currency
        if month_to_date is not UNSET:
            field_dict["monthToDate"] = month_to_date
        if forecast is not UNSET:
            field_dict["forecast"] = forecast
        if last_month is not UNSET:
            field_dict["lastMonth"] = last_month
        if change_pct is not UNSET:
            field_dict["changePct"] = change_pct
        if quantities is not UNSET:
            field_dict["quantities"] = quantities

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ai_meter_quantity import AiMeterQuantity

        d = dict(src_dict)
        currency = d.pop("currency", UNSET)

        month_to_date = d.pop("monthToDate", UNSET)

        forecast = d.pop("forecast", UNSET)

        last_month = d.pop("lastMonth", UNSET)

        change_pct = d.pop("changePct", UNSET)

        _quantities = d.pop("quantities", UNSET)
        quantities: list[AiMeterQuantity] | Unset = UNSET
        if _quantities is not UNSET:
            quantities = []
            for quantities_item_data in _quantities:
                quantities_item = AiMeterQuantity.from_dict(quantities_item_data)

                quantities.append(quantities_item)

        ai_spend_unattributed = cls(
            currency=currency,
            month_to_date=month_to_date,
            forecast=forecast,
            last_month=last_month,
            change_pct=change_pct,
            quantities=quantities,
        )

        ai_spend_unattributed.additional_properties = d
        return ai_spend_unattributed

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
