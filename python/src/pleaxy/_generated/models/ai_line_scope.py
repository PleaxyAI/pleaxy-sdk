from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.ai_line_scope_invoicer import (
    AiLineScopeInvoicer,
    check_ai_line_scope_invoicer,
)
from ..models.ai_line_scope_meter import AiLineScopeMeter, check_ai_line_scope_meter
from ..models.ai_line_scope_vendor import AiLineScopeVendor, check_ai_line_scope_vendor
from ..types import UNSET, Unset

T = TypeVar("T", bound="AiLineScope")


@_attrs_define
class AiLineScope:
    """
    Attributes:
        invoicer (AiLineScopeInvoicer | Unset):
        vendor (AiLineScopeVendor | Unset):
        model (str | Unset):
        meter (AiLineScopeMeter | Unset):
        region (str | Unset):
    """

    invoicer: AiLineScopeInvoicer | Unset = UNSET
    vendor: AiLineScopeVendor | Unset = UNSET
    model: str | Unset = UNSET
    meter: AiLineScopeMeter | Unset = UNSET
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
        invoicer: AiLineScopeInvoicer | Unset
        if isinstance(_invoicer, Unset):
            invoicer = UNSET
        else:
            invoicer = check_ai_line_scope_invoicer(_invoicer)

        _vendor = d.pop("vendor", UNSET)
        vendor: AiLineScopeVendor | Unset
        if isinstance(_vendor, Unset):
            vendor = UNSET
        else:
            vendor = check_ai_line_scope_vendor(_vendor)

        model = d.pop("model", UNSET)

        _meter = d.pop("meter", UNSET)
        meter: AiLineScopeMeter | Unset
        if isinstance(_meter, Unset):
            meter = UNSET
        else:
            meter = check_ai_line_scope_meter(_meter)

        region = d.pop("region", UNSET)

        ai_line_scope = cls(
            invoicer=invoicer,
            vendor=vendor,
            model=model,
            meter=meter,
            region=region,
        )

        ai_line_scope.additional_properties = d
        return ai_line_scope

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
