from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.contract_ai_scope_input_invoicer import (
    ContractAiScopeInputInvoicer,
    check_contract_ai_scope_input_invoicer,
)
from ..models.contract_ai_scope_input_meter import (
    ContractAiScopeInputMeter,
    check_contract_ai_scope_input_meter,
)
from ..models.contract_ai_scope_input_vendor import (
    ContractAiScopeInputVendor,
    check_contract_ai_scope_input_vendor,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractAiScopeInput")


@_attrs_define
class ContractAiScopeInput:
    """
    Attributes:
        vendor (ContractAiScopeInputVendor):
        model (str):
        meter (ContractAiScopeInputMeter):
        invoicer (ContractAiScopeInputInvoicer | Unset):
        region (str | Unset):
    """

    vendor: ContractAiScopeInputVendor
    model: str
    meter: ContractAiScopeInputMeter
    invoicer: ContractAiScopeInputInvoicer | Unset = UNSET
    region: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        vendor: str = self.vendor

        model = self.model

        meter: str = self.meter

        invoicer: str | Unset = UNSET
        if not isinstance(self.invoicer, Unset):
            invoicer = self.invoicer

        region = self.region

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "vendor": vendor,
                "model": model,
                "meter": meter,
            }
        )
        if invoicer is not UNSET:
            field_dict["invoicer"] = invoicer
        if region is not UNSET:
            field_dict["region"] = region

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        vendor = check_contract_ai_scope_input_vendor(d.pop("vendor"))

        model = d.pop("model")

        meter = check_contract_ai_scope_input_meter(d.pop("meter"))

        _invoicer = d.pop("invoicer", UNSET)
        invoicer: ContractAiScopeInputInvoicer | Unset
        if isinstance(_invoicer, Unset):
            invoicer = UNSET
        else:
            invoicer = check_contract_ai_scope_input_invoicer(_invoicer)

        region = d.pop("region", UNSET)

        contract_ai_scope_input = cls(
            vendor=vendor,
            model=model,
            meter=meter,
            invoicer=invoicer,
            region=region,
        )

        contract_ai_scope_input.additional_properties = d
        return contract_ai_scope_input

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
