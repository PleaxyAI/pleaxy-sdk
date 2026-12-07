from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.contract_term_ai_invoicer import (
    ContractTermAiInvoicer,
    check_contract_term_ai_invoicer,
)
from ..models.contract_term_ai_meter import (
    ContractTermAiMeter,
    check_contract_term_ai_meter,
)
from ..models.contract_term_ai_vendor import (
    ContractTermAiVendor,
    check_contract_term_ai_vendor,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractTermAi")


@_attrs_define
class ContractTermAi:
    """
    Attributes:
        vendor (Union[Unset, ContractTermAiVendor]):
        model (Union[Unset, str]):
        meter (Union[Unset, ContractTermAiMeter]):
        region (Union[Unset, str]):
        invoicer (Union[Unset, ContractTermAiInvoicer]):
    """

    vendor: Union[Unset, ContractTermAiVendor] = UNSET
    model: Union[Unset, str] = UNSET
    meter: Union[Unset, ContractTermAiMeter] = UNSET
    region: Union[Unset, str] = UNSET
    invoicer: Union[Unset, ContractTermAiInvoicer] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        vendor: Union[Unset, str] = UNSET
        if not isinstance(self.vendor, Unset):
            vendor = self.vendor

        model = self.model

        meter: Union[Unset, str] = UNSET
        if not isinstance(self.meter, Unset):
            meter = self.meter

        region = self.region

        invoicer: Union[Unset, str] = UNSET
        if not isinstance(self.invoicer, Unset):
            invoicer = self.invoicer

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if vendor is not UNSET:
            field_dict["vendor"] = vendor
        if model is not UNSET:
            field_dict["model"] = model
        if meter is not UNSET:
            field_dict["meter"] = meter
        if region is not UNSET:
            field_dict["region"] = region
        if invoicer is not UNSET:
            field_dict["invoicer"] = invoicer

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        _vendor = d.pop("vendor", UNSET)
        vendor: Union[Unset, ContractTermAiVendor]
        if isinstance(_vendor, Unset):
            vendor = UNSET
        else:
            vendor = check_contract_term_ai_vendor(_vendor)

        model = d.pop("model", UNSET)

        _meter = d.pop("meter", UNSET)
        meter: Union[Unset, ContractTermAiMeter]
        if isinstance(_meter, Unset):
            meter = UNSET
        else:
            meter = check_contract_term_ai_meter(_meter)

        region = d.pop("region", UNSET)

        _invoicer = d.pop("invoicer", UNSET)
        invoicer: Union[Unset, ContractTermAiInvoicer]
        if isinstance(_invoicer, Unset):
            invoicer = UNSET
        else:
            invoicer = check_contract_term_ai_invoicer(_invoicer)

        contract_term_ai = cls(
            vendor=vendor,
            model=model,
            meter=meter,
            region=region,
            invoicer=invoicer,
        )

        contract_term_ai.additional_properties = d
        return contract_term_ai

    @property
    def additional_keys(self) -> List[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
