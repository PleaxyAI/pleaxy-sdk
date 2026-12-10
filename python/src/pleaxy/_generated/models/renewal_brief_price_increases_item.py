from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RenewalBriefPriceIncreasesItem")


@_attrs_define
class RenewalBriefPriceIncreasesItem:
    """
    Attributes:
        version (Union[Unset, float]):
        effective_from (Union[Unset, str]):
        term_description (Union[Unset, str]):
        from_ (Union[Unset, float]):
        to (Union[Unset, float]):
        rise_percent (Union[Unset, float]):
        cap_percent (Union[Unset, float]):
    """

    version: Union[Unset, float] = UNSET
    effective_from: Union[Unset, str] = UNSET
    term_description: Union[Unset, str] = UNSET
    from_: Union[Unset, float] = UNSET
    to: Union[Unset, float] = UNSET
    rise_percent: Union[Unset, float] = UNSET
    cap_percent: Union[Unset, float] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        version = self.version

        effective_from = self.effective_from

        term_description = self.term_description

        from_ = self.from_

        to = self.to

        rise_percent = self.rise_percent

        cap_percent = self.cap_percent

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if version is not UNSET:
            field_dict["version"] = version
        if effective_from is not UNSET:
            field_dict["effectiveFrom"] = effective_from
        if term_description is not UNSET:
            field_dict["termDescription"] = term_description
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if rise_percent is not UNSET:
            field_dict["risePercent"] = rise_percent
        if cap_percent is not UNSET:
            field_dict["capPercent"] = cap_percent

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        version = d.pop("version", UNSET)

        effective_from = d.pop("effectiveFrom", UNSET)

        term_description = d.pop("termDescription", UNSET)

        from_ = d.pop("from", UNSET)

        to = d.pop("to", UNSET)

        rise_percent = d.pop("risePercent", UNSET)

        cap_percent = d.pop("capPercent", UNSET)

        renewal_brief_price_increases_item = cls(
            version=version,
            effective_from=effective_from,
            term_description=term_description,
            from_=from_,
            to=to,
            rise_percent=rise_percent,
            cap_percent=cap_percent,
        )

        renewal_brief_price_increases_item.additional_properties = d
        return renewal_brief_price_increases_item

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
