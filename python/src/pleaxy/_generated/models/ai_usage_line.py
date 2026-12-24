from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.ai_usage_line_invoicer import (
    AiUsageLineInvoicer,
    check_ai_usage_line_invoicer,
)
from ..models.ai_usage_line_meter import AiUsageLineMeter, check_ai_usage_line_meter
from ..models.ai_usage_line_shape import AiUsageLineShape, check_ai_usage_line_shape
from ..models.ai_usage_line_source import AiUsageLineSource, check_ai_usage_line_source
from ..models.ai_usage_line_unit import AiUsageLineUnit, check_ai_usage_line_unit
from ..models.ai_usage_line_vendor import AiUsageLineVendor, check_ai_usage_line_vendor
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_usage_line_attribution import AiUsageLineAttribution
    from ..models.ai_usage_line_credits import AiUsageLineCredits


T = TypeVar("T", bound="AiUsageLine")


@_attrs_define
class AiUsageLine:
    """
    Attributes:
        invoicer_id (str | Unset):
        invoicer (AiUsageLineInvoicer | Unset):
        vendor (AiUsageLineVendor | Unset):
        model (str | Unset):
        shape (AiUsageLineShape | Unset):
        meter (AiUsageLineMeter | Unset):
        region (str | Unset):
        day (str | Unset):
        quantity (float | Unset):
        unit (AiUsageLineUnit | Unset):
        credits_ (AiUsageLineCredits | Unset):
        amount (float | Unset):
        currency (str | Unset):
        unit_price (float | Unset):
        attribution (AiUsageLineAttribution | Unset):
        source (AiUsageLineSource | Unset):
        raw_service (str | Unset):
        raw_usage_type (str | Unset):
    """

    invoicer_id: str | Unset = UNSET
    invoicer: AiUsageLineInvoicer | Unset = UNSET
    vendor: AiUsageLineVendor | Unset = UNSET
    model: str | Unset = UNSET
    shape: AiUsageLineShape | Unset = UNSET
    meter: AiUsageLineMeter | Unset = UNSET
    region: str | Unset = UNSET
    day: str | Unset = UNSET
    quantity: float | Unset = UNSET
    unit: AiUsageLineUnit | Unset = UNSET
    credits_: AiUsageLineCredits | Unset = UNSET
    amount: float | Unset = UNSET
    currency: str | Unset = UNSET
    unit_price: float | Unset = UNSET
    attribution: AiUsageLineAttribution | Unset = UNSET
    source: AiUsageLineSource | Unset = UNSET
    raw_service: str | Unset = UNSET
    raw_usage_type: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoicer_id = self.invoicer_id

        invoicer: str | Unset = UNSET
        if not isinstance(self.invoicer, Unset):
            invoicer = self.invoicer

        vendor: str | Unset = UNSET
        if not isinstance(self.vendor, Unset):
            vendor = self.vendor

        model = self.model

        shape: str | Unset = UNSET
        if not isinstance(self.shape, Unset):
            shape = self.shape

        meter: str | Unset = UNSET
        if not isinstance(self.meter, Unset):
            meter = self.meter

        region = self.region

        day = self.day

        quantity = self.quantity

        unit: str | Unset = UNSET
        if not isinstance(self.unit, Unset):
            unit = self.unit

        credits_: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credits_, Unset):
            credits_ = self.credits_.to_dict()

        amount = self.amount

        currency = self.currency

        unit_price = self.unit_price

        attribution: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attribution, Unset):
            attribution = self.attribution.to_dict()

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        raw_service = self.raw_service

        raw_usage_type = self.raw_usage_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoicer_id is not UNSET:
            field_dict["invoicerId"] = invoicer_id
        if invoicer is not UNSET:
            field_dict["invoicer"] = invoicer
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if model is not UNSET:
            field_dict["model"] = model
        if shape is not UNSET:
            field_dict["shape"] = shape
        if meter is not UNSET:
            field_dict["meter"] = meter
        if region is not UNSET:
            field_dict["region"] = region
        if day is not UNSET:
            field_dict["day"] = day
        if quantity is not UNSET:
            field_dict["quantity"] = quantity
        if unit is not UNSET:
            field_dict["unit"] = unit
        if credits_ is not UNSET:
            field_dict["credits"] = credits_
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if attribution is not UNSET:
            field_dict["attribution"] = attribution
        if source is not UNSET:
            field_dict["source"] = source
        if raw_service is not UNSET:
            field_dict["rawService"] = raw_service
        if raw_usage_type is not UNSET:
            field_dict["rawUsageType"] = raw_usage_type

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ai_usage_line_attribution import AiUsageLineAttribution
        from ..models.ai_usage_line_credits import AiUsageLineCredits

        d = dict(src_dict)
        invoicer_id = d.pop("invoicerId", UNSET)

        _invoicer = d.pop("invoicer", UNSET)
        invoicer: AiUsageLineInvoicer | Unset
        if isinstance(_invoicer, Unset):
            invoicer = UNSET
        else:
            invoicer = check_ai_usage_line_invoicer(_invoicer)

        _vendor = d.pop("vendor", UNSET)
        vendor: AiUsageLineVendor | Unset
        if isinstance(_vendor, Unset):
            vendor = UNSET
        else:
            vendor = check_ai_usage_line_vendor(_vendor)

        model = d.pop("model", UNSET)

        _shape = d.pop("shape", UNSET)
        shape: AiUsageLineShape | Unset
        if isinstance(_shape, Unset):
            shape = UNSET
        else:
            shape = check_ai_usage_line_shape(_shape)

        _meter = d.pop("meter", UNSET)
        meter: AiUsageLineMeter | Unset
        if isinstance(_meter, Unset):
            meter = UNSET
        else:
            meter = check_ai_usage_line_meter(_meter)

        region = d.pop("region", UNSET)

        day = d.pop("day", UNSET)

        quantity = d.pop("quantity", UNSET)

        _unit = d.pop("unit", UNSET)
        unit: AiUsageLineUnit | Unset
        if isinstance(_unit, Unset):
            unit = UNSET
        else:
            unit = check_ai_usage_line_unit(_unit)

        _credits_ = d.pop("credits", UNSET)
        credits_: AiUsageLineCredits | Unset
        if isinstance(_credits_, Unset):
            credits_ = UNSET
        else:
            credits_ = AiUsageLineCredits.from_dict(_credits_)

        amount = d.pop("amount", UNSET)

        currency = d.pop("currency", UNSET)

        unit_price = d.pop("unitPrice", UNSET)

        _attribution = d.pop("attribution", UNSET)
        attribution: AiUsageLineAttribution | Unset
        if isinstance(_attribution, Unset):
            attribution = UNSET
        else:
            attribution = AiUsageLineAttribution.from_dict(_attribution)

        _source = d.pop("source", UNSET)
        source: AiUsageLineSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_ai_usage_line_source(_source)

        raw_service = d.pop("rawService", UNSET)

        raw_usage_type = d.pop("rawUsageType", UNSET)

        ai_usage_line = cls(
            invoicer_id=invoicer_id,
            invoicer=invoicer,
            vendor=vendor,
            model=model,
            shape=shape,
            meter=meter,
            region=region,
            day=day,
            quantity=quantity,
            unit=unit,
            credits_=credits_,
            amount=amount,
            currency=currency,
            unit_price=unit_price,
            attribution=attribution,
            source=source,
            raw_service=raw_service,
            raw_usage_type=raw_usage_type,
        )

        ai_usage_line.additional_properties = d
        return ai_usage_line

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
