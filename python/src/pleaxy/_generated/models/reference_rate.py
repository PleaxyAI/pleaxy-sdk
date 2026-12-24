from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.reference_rate_attribution import ReferenceRateAttribution


T = TypeVar("T", bound="ReferenceRate")


@_attrs_define
class ReferenceRate:
    """
    Attributes:
        from_ (str | Unset):
        to (str | Unset):
        rate (float | Unset):
        date (str | Unset):
        source (str | Unset):
        attribution (ReferenceRateAttribution | Unset):
    """

    from_: str | Unset = UNSET
    to: str | Unset = UNSET
    rate: float | Unset = UNSET
    date: str | Unset = UNSET
    source: str | Unset = UNSET
    attribution: ReferenceRateAttribution | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_ = self.from_

        to = self.to

        rate = self.rate

        date = self.date

        source = self.source

        attribution: dict[str, Any] | Unset = UNSET
        if not isinstance(self.attribution, Unset):
            attribution = self.attribution.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if rate is not UNSET:
            field_dict["rate"] = rate
        if date is not UNSET:
            field_dict["date"] = date
        if source is not UNSET:
            field_dict["source"] = source
        if attribution is not UNSET:
            field_dict["attribution"] = attribution

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.reference_rate_attribution import ReferenceRateAttribution

        d = dict(src_dict)
        from_ = d.pop("from", UNSET)

        to = d.pop("to", UNSET)

        rate = d.pop("rate", UNSET)

        date = d.pop("date", UNSET)

        source = d.pop("source", UNSET)

        _attribution = d.pop("attribution", UNSET)
        attribution: ReferenceRateAttribution | Unset
        if isinstance(_attribution, Unset):
            attribution = UNSET
        else:
            attribution = ReferenceRateAttribution.from_dict(_attribution)

        reference_rate = cls(
            from_=from_,
            to=to,
            rate=rate,
            date=date,
            source=source,
            attribution=attribution,
        )

        reference_rate.additional_properties = d
        return reference_rate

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
