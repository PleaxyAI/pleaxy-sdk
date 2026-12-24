from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.ai_po_line_suggestion_ai_invoicer import (
    AiPoLineSuggestionAiInvoicer,
    check_ai_po_line_suggestion_ai_invoicer,
)
from ..models.ai_po_line_suggestion_ai_meter import (
    AiPoLineSuggestionAiMeter,
    check_ai_po_line_suggestion_ai_meter,
)
from ..models.ai_po_line_suggestion_ai_vendor import (
    AiPoLineSuggestionAiVendor,
    check_ai_po_line_suggestion_ai_vendor,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="AiPoLineSuggestionAi")


@_attrs_define
class AiPoLineSuggestionAi:
    """
    Attributes:
        invoicer (AiPoLineSuggestionAiInvoicer | Unset):
        vendor (AiPoLineSuggestionAiVendor | Unset):
        model (str | Unset):
        meter (AiPoLineSuggestionAiMeter | Unset):
        region (str | Unset):
    """

    invoicer: AiPoLineSuggestionAiInvoicer | Unset = UNSET
    vendor: AiPoLineSuggestionAiVendor | Unset = UNSET
    model: str | Unset = UNSET
    meter: AiPoLineSuggestionAiMeter | Unset = UNSET
    region: str | Unset = UNSET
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

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _invoicer = d.pop("invoicer", UNSET)
        invoicer: AiPoLineSuggestionAiInvoicer | Unset
        if isinstance(_invoicer, Unset):
            invoicer = UNSET
        else:
            invoicer = check_ai_po_line_suggestion_ai_invoicer(_invoicer)

        _vendor = d.pop("vendor", UNSET)
        vendor: AiPoLineSuggestionAiVendor | Unset
        if isinstance(_vendor, Unset):
            vendor = UNSET
        else:
            vendor = check_ai_po_line_suggestion_ai_vendor(_vendor)

        model = d.pop("model", UNSET)

        _meter = d.pop("meter", UNSET)
        meter: AiPoLineSuggestionAiMeter | Unset
        if isinstance(_meter, Unset):
            meter = UNSET
        else:
            meter = check_ai_po_line_suggestion_ai_meter(_meter)

        region = d.pop("region", UNSET)

        ai_po_line_suggestion_ai = cls(
            invoicer=invoicer,
            vendor=vendor,
            model=model,
            meter=meter,
            region=region,
        )

        ai_po_line_suggestion_ai.additional_properties = d
        return ai_po_line_suggestion_ai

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
