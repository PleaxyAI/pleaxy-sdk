from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="PriceTier")


@_attrs_define
class PriceTier:
    """
    Attributes:
        from_ (Union[Unset, float]):
        up_to (Union[Unset, float]):
        unit_price (Union[Unset, float]):
        percent (Union[Unset, float]):
    """

    from_: Union[Unset, float] = UNSET
    up_to: Union[Unset, float] = UNSET
    unit_price: Union[Unset, float] = UNSET
    percent: Union[Unset, float] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        from_ = self.from_

        up_to = self.up_to

        unit_price = self.unit_price

        percent = self.percent

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if from_ is not UNSET:
            field_dict["from"] = from_
        if up_to is not UNSET:
            field_dict["upTo"] = up_to
        if unit_price is not UNSET:
            field_dict["unitPrice"] = unit_price
        if percent is not UNSET:
            field_dict["percent"] = percent

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        from_ = d.pop("from", UNSET)

        up_to = d.pop("upTo", UNSET)

        unit_price = d.pop("unitPrice", UNSET)

        percent = d.pop("percent", UNSET)

        price_tier = cls(
            from_=from_,
            up_to=up_to,
            unit_price=unit_price,
            percent=percent,
        )

        price_tier.additional_properties = d
        return price_tier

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
