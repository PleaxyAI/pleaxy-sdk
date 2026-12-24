from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.late_fee_terms_interest_per import (
    LateFeeTermsInterestPer,
    check_late_fee_terms_interest_per,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="LateFeeTermsInterest")


@_attrs_define
class LateFeeTermsInterest:
    """
    Attributes:
        rate_pct (float | Unset):
        per (LateFeeTermsInterestPer | Unset):
    """

    rate_pct: float | Unset = UNSET
    per: LateFeeTermsInterestPer | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rate_pct = self.rate_pct

        per: str | Unset = UNSET
        if not isinstance(self.per, Unset):
            per = self.per

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if rate_pct is not UNSET:
            field_dict["ratePct"] = rate_pct
        if per is not UNSET:
            field_dict["per"] = per

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        rate_pct = d.pop("ratePct", UNSET)

        _per = d.pop("per", UNSET)
        per: LateFeeTermsInterestPer | Unset
        if isinstance(_per, Unset):
            per = UNSET
        else:
            per = check_late_fee_terms_interest_per(_per)

        late_fee_terms_interest = cls(
            rate_pct=rate_pct,
            per=per,
        )

        late_fee_terms_interest.additional_properties = d
        return late_fee_terms_interest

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
