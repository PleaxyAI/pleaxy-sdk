from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="RenewalBriefCommitmentsItemPeriod")


@_attrs_define
class RenewalBriefCommitmentsItemPeriod:
    """
    Attributes:
        from_ (str | Unset):
        to (str | Unset):
        invoiced (float | Unset):
        projected (float | Unset):
        shortfall (float | Unset):
    """

    from_: str | Unset = UNSET
    to: str | Unset = UNSET
    invoiced: float | Unset = UNSET
    projected: float | Unset = UNSET
    shortfall: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_

        to = self.to

        invoiced = self.invoiced

        projected = self.projected

        shortfall = self.shortfall

        field_dict: dict[str, Any] = {}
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
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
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
