from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.renewal_brief_notice_renews import (
    RenewalBriefNoticeRenews,
    check_renewal_brief_notice_renews,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RenewalBriefNotice")


@_attrs_define
class RenewalBriefNotice:
    """
    Attributes:
        notice_by (Union[Unset, str]):
        notice_days (Union[Unset, float]):
        days_left (Union[Unset, float]):
        renews (Union[Unset, RenewalBriefNoticeRenews]):
    """

    notice_by: Union[Unset, str] = UNSET
    notice_days: Union[Unset, float] = UNSET
    days_left: Union[Unset, float] = UNSET
    renews: Union[Unset, RenewalBriefNoticeRenews] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        notice_by = self.notice_by

        notice_days = self.notice_days

        days_left = self.days_left

        renews: Union[Unset, str] = UNSET
        if not isinstance(self.renews, Unset):
            renews = self.renews

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if notice_by is not UNSET:
            field_dict["noticeBy"] = notice_by
        if notice_days is not UNSET:
            field_dict["noticeDays"] = notice_days
        if days_left is not UNSET:
            field_dict["daysLeft"] = days_left
        if renews is not UNSET:
            field_dict["renews"] = renews

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        notice_by = d.pop("noticeBy", UNSET)

        notice_days = d.pop("noticeDays", UNSET)

        days_left = d.pop("daysLeft", UNSET)

        _renews = d.pop("renews", UNSET)
        renews: Union[Unset, RenewalBriefNoticeRenews]
        if isinstance(_renews, Unset):
            renews = UNSET
        else:
            renews = check_renewal_brief_notice_renews(_renews)

        renewal_brief_notice = cls(
            notice_by=notice_by,
            notice_days=notice_days,
            days_left=days_left,
            renews=renews,
        )

        renewal_brief_notice.additional_properties = d
        return renewal_brief_notice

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
