from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SeatReview")


@_attrs_define
class SeatReview:
    """
    Attributes:
        app_label (Union[Unset, str]):
        paid (Union[Unset, float]):
        active (Union[Unset, float]):
        unused (Union[Unset, float]):
        window_days (Union[Unset, float]):
        read_at (Union[Unset, str]):
    """

    app_label: Union[Unset, str] = UNSET
    paid: Union[Unset, float] = UNSET
    active: Union[Unset, float] = UNSET
    unused: Union[Unset, float] = UNSET
    window_days: Union[Unset, float] = UNSET
    read_at: Union[Unset, str] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        app_label = self.app_label

        paid = self.paid

        active = self.active

        unused = self.unused

        window_days = self.window_days

        read_at = self.read_at

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if app_label is not UNSET:
            field_dict["appLabel"] = app_label
        if paid is not UNSET:
            field_dict["paid"] = paid
        if active is not UNSET:
            field_dict["active"] = active
        if unused is not UNSET:
            field_dict["unused"] = unused
        if window_days is not UNSET:
            field_dict["windowDays"] = window_days
        if read_at is not UNSET:
            field_dict["readAt"] = read_at

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        app_label = d.pop("appLabel", UNSET)

        paid = d.pop("paid", UNSET)

        active = d.pop("active", UNSET)

        unused = d.pop("unused", UNSET)

        window_days = d.pop("windowDays", UNSET)

        read_at = d.pop("readAt", UNSET)

        seat_review = cls(
            app_label=app_label,
            paid=paid,
            active=active,
            unused=unused,
            window_days=window_days,
            read_at=read_at,
        )

        seat_review.additional_properties = d
        return seat_review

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
