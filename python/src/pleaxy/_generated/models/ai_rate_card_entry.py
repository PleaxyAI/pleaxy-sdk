from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.ai_rate_card_entry_invoicer import (
    AiRateCardEntryInvoicer,
    check_ai_rate_card_entry_invoicer,
)
from ..models.ai_rate_card_entry_meter import (
    AiRateCardEntryMeter,
    check_ai_rate_card_entry_meter,
)
from ..models.ai_rate_card_entry_unit import (
    AiRateCardEntryUnit,
    check_ai_rate_card_entry_unit,
)
from ..models.ai_rate_card_entry_vendor import (
    AiRateCardEntryVendor,
    check_ai_rate_card_entry_vendor,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="AiRateCardEntry")


@_attrs_define
class AiRateCardEntry:
    """
    Attributes:
        invoicer (AiRateCardEntryInvoicer | Unset):
        vendor (AiRateCardEntryVendor | Unset):
        model (str | Unset):
        meter (AiRateCardEntryMeter | Unset):
        region (str | Unset):
        unit (AiRateCardEntryUnit | Unset):
        unit_price (float | Unset):
        currency (str | Unset):
        effective_from (str | Unset):
        effective_to (str | Unset):
        source_url (str | Unset):
    """

    invoicer: AiRateCardEntryInvoicer | Unset = UNSET
    vendor: AiRateCardEntryVendor | Unset = UNSET
    model: str | Unset = UNSET
    meter: AiRateCardEntryMeter | Unset = UNSET
    region: str | Unset = UNSET
    unit: AiRateCardEntryUnit | Unset = UNSET
    unit_price: float | Unset = UNSET
    currency: str | Unset = UNSET
    effective_from: str | Unset = UNSET
    effective_to: str | Unset = UNSET
    source_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoicer: str | Unset = UNSET
        if not isinstance(self.invoicer, Unset):
            invoicer = self.invoicer

        vendor: str | Unset = UNSET
        if not isinstance(self.vendor, Unset):
            vendor = self.vendor

        model = self.model

        meter: str | Unset = UNSET
        if not isinstance(self.meter, Unset):
            meter = self.meter

        region = self.region

        unit: str | Unset = UNSET
        if not isinstance(self.unit, Unset):
            unit = self.unit

        unit_price = self.unit_price

        currency = self.currency

        effective_from = self.effective_from

        effective_to = self.effective_to

        source_url = self.source_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoicer is not UNSET:
            field_dict["invoicer"] = invoicer
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if model is not UNSET:
            field_dict["model"] = model
        if meter is not UNSET:
            field_dict["meter"] = meter
        if region is not UNSET:
            field_dict["region"] = region
        if unit is not UNSET:
            field_dict["unit"] = unit
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if currency is not UNSET:
            field_dict["currency"] = currency
        if effective_from is not UNSET:
            field_dict["effectiveFrom"] = effective_from
        if effective_to is not UNSET:
            field_dict["effectiveTo"] = effective_to
        if source_url is not UNSET:
            field_dict["sourceUrl"] = source_url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _invoicer = d.pop("invoicer", UNSET)
        invoicer: AiRateCardEntryInvoicer | Unset
        if isinstance(_invoicer, Unset):
            invoicer = UNSET
        else:
            invoicer = check_ai_rate_card_entry_invoicer(_invoicer)

        _vendor = d.pop("vendor", UNSET)
        vendor: AiRateCardEntryVendor | Unset
        if isinstance(_vendor, Unset):
            vendor = UNSET
        else:
            vendor = check_ai_rate_card_entry_vendor(_vendor)

        model = d.pop("model", UNSET)

        _meter = d.pop("meter", UNSET)
        meter: AiRateCardEntryMeter | Unset
        if isinstance(_meter, Unset):
            meter = UNSET
        else:
            meter = check_ai_rate_card_entry_meter(_meter)

        region = d.pop("region", UNSET)

        _unit = d.pop("unit", UNSET)
        unit: AiRateCardEntryUnit | Unset
        if isinstance(_unit, Unset):
            unit = UNSET
        else:
            unit = check_ai_rate_card_entry_unit(_unit)

        unit_price = d.pop("unitPrice", UNSET)

        currency = d.pop("currency", UNSET)

        effective_from = d.pop("effectiveFrom", UNSET)

        effective_to = d.pop("effectiveTo", UNSET)

        source_url = d.pop("sourceUrl", UNSET)

        ai_rate_card_entry = cls(
            invoicer=invoicer,
            vendor=vendor,
            model=model,
            meter=meter,
            region=region,
            unit=unit,
            unit_price=unit_price,
            currency=currency,
            effective_from=effective_from,
            effective_to=effective_to,
            source_url=source_url,
        )

        ai_rate_card_entry.additional_properties = d
        return ai_rate_card_entry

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
