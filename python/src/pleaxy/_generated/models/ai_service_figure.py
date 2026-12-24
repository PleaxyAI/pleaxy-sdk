from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="AiServiceFigure")


@_attrs_define
class AiServiceFigure:
    """
    Attributes:
        service (str | Unset):
        month_to_date (float | Unset):
        forecast (float | Unset):
        last_month (float | Unset):
        change_pct (float | Unset):
    """

    service: str | Unset = UNSET
    month_to_date: float | Unset = UNSET
    forecast: float | Unset = UNSET
    last_month: float | Unset = UNSET
    change_pct: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        service = self.service

        month_to_date = self.month_to_date

        forecast = self.forecast

        last_month = self.last_month

        change_pct = self.change_pct

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if service is not UNSET:
            field_dict["service"] = service
        if month_to_date is not UNSET:
            field_dict["monthToDate"] = month_to_date
        if forecast is not UNSET:
            field_dict["forecast"] = forecast
        if last_month is not UNSET:
            field_dict["lastMonth"] = last_month
        if change_pct is not UNSET:
            field_dict["changePct"] = change_pct

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        service = d.pop("service", UNSET)

        month_to_date = d.pop("monthToDate", UNSET)

        forecast = d.pop("forecast", UNSET)

        last_month = d.pop("lastMonth", UNSET)

        change_pct = d.pop("changePct", UNSET)

        ai_service_figure = cls(
            service=service,
            month_to_date=month_to_date,
            forecast=forecast,
            last_month=last_month,
            change_pct=change_pct,
        )

        ai_service_figure.additional_properties = d
        return ai_service_figure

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
