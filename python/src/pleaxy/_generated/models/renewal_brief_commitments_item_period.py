from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RenewalBriefCommitmentsItemPeriod")


@_attrs_define
class RenewalBriefCommitmentsItemPeriod:
    """
    Attributes:
        from_ (Union[Unset, str]):
        to (Union[Unset, str]):
        invoiced (Union[Unset, float]):
        projected (Union[Unset, float]):
        shortfall (Union[Unset, float]):
    """

    from_: Union[Unset, str] = UNSET
    to: Union[Unset, str] = UNSET
    invoiced: Union[Unset, float] = UNSET
    projected: Union[Unset, float] = UNSET
    shortfall: Union[Unset, float] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        from_ = self.from_

        to = self.to

        invoiced = self.invoiced

        projected = self.projected

        shortfall = self.shortfall

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if invoiced is not UNSET:
            field_dict["invoiced"] = invoiced
        if projected is not UNSET:
            field_dict["projected"] = projected
        if shortfall is not UNSET:
            field_dict["shortfall"] = shortfall

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        from_ = d.pop("from", UNSET)

        to = d.pop("to", UNSET)

        invoiced = d.pop("invoiced", UNSET)

        projected = d.pop("projected", UNSET)

        shortfall = d.pop("shortfall", UNSET)

        renewal_brief_commitments_item_period = cls(
            from_=from_,
            to=to,
            invoiced=invoiced,
            projected=projected,
            shortfall=shortfall,
        )

        renewal_brief_commitments_item_period.additional_properties = d
        return renewal_brief_commitments_item_period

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
