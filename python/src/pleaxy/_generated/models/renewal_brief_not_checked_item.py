from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.renewal_brief_not_checked_item_kind import (
    RenewalBriefNotCheckedItemKind,
    check_renewal_brief_not_checked_item_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RenewalBriefNotCheckedItem")


@_attrs_define
class RenewalBriefNotCheckedItem:
    """
    Attributes:
        kind (Union[Unset, RenewalBriefNotCheckedItemKind]):
        summary (Union[Unset, str]):
    """

    kind: Union[Unset, RenewalBriefNotCheckedItemKind] = UNSET
    summary: Union[Unset, str] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        kind: Union[Unset, str] = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        summary = self.summary

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if summary is not UNSET:
            field_dict["summary"] = summary

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        _kind = d.pop("kind", UNSET)
        kind: Union[Unset, RenewalBriefNotCheckedItemKind]
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_renewal_brief_not_checked_item_kind(_kind)

        summary = d.pop("summary", UNSET)

        renewal_brief_not_checked_item = cls(
            kind=kind,
            summary=summary,
        )

        renewal_brief_not_checked_item.additional_properties = d
        return renewal_brief_not_checked_item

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
