from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractUsageScopeInput")


@_attrs_define
class ContractUsageScopeInput:
    """
    Attributes:
        sku (str): The SKU as the supplier's bill names it (AWS's usage type, a FOCUS SKU meter or id); * stands for any
            run of characters.
        service (Union[Unset, str]): Only for this service, as the bill names it (FOCUS ServiceName).
        region (Union[Unset, str]): Only for this region (FOCUS RegionId).
        unit (Union[Unset, str]): The unit the rate is per, for the reader (e.g. Hours, GB).
    """

    sku: str
    service: Union[Unset, str] = UNSET
    region: Union[Unset, str] = UNSET
    unit: Union[Unset, str] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        sku = self.sku

        service = self.service

        region = self.region

        unit = self.unit

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "sku": sku,
            }
        )
        if service is not UNSET:
            field_dict["service"] = service
        if region is not UNSET:
            field_dict["region"] = region
        if unit is not UNSET:
            field_dict["unit"] = unit

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        sku = d.pop("sku")

        service = d.pop("service", UNSET)

        region = d.pop("region", UNSET)

        unit = d.pop("unit", UNSET)

        contract_usage_scope_input = cls(
            sku=sku,
            service=service,
            region=region,
            unit=unit,
        )

        contract_usage_scope_input.additional_properties = d
        return contract_usage_scope_input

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
