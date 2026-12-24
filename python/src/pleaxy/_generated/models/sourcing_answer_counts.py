from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SourcingAnswerCounts")


@_attrs_define
class SourcingAnswerCounts:
    """
    Attributes:
        invited (float | Unset):
        submitted (float | Unset):
        declined (float | Unset):
    """

    invited: float | Unset = UNSET
    submitted: float | Unset = UNSET
    declined: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invited = self.invited

        submitted = self.submitted

        declined = self.declined

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invited is not UNSET:
            field_dict["invited"] = invited
        if submitted is not UNSET:
            field_dict["submitted"] = submitted
        if declined is not UNSET:
            field_dict["declined"] = declined

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        invited = d.pop("invited", UNSET)

        submitted = d.pop("submitted", UNSET)

        declined = d.pop("declined", UNSET)

        sourcing_answer_counts = cls(
            invited=invited,
            submitted=submitted,
            declined=declined,
        )

        sourcing_answer_counts.additional_properties = d
        return sourcing_answer_counts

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
