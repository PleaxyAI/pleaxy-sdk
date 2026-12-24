from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.renewal_brief_commitments_item_per import (
    RenewalBriefCommitmentsItemPer,
    check_renewal_brief_commitments_item_per,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.renewal_brief_commitments_item_period import (
        RenewalBriefCommitmentsItemPeriod,
    )


T = TypeVar("T", bound="RenewalBriefCommitmentsItem")


@_attrs_define
class RenewalBriefCommitmentsItem:
    """
    Attributes:
        amount (float | Unset):
        per (RenewalBriefCommitmentsItemPer | Unset):
        summary (str | Unset):
        period (RenewalBriefCommitmentsItemPeriod | Unset):
    """

    amount: float | Unset = UNSET
    per: RenewalBriefCommitmentsItemPer | Unset = UNSET
    summary: str | Unset = UNSET
    period: RenewalBriefCommitmentsItemPeriod | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        amount = self.amount

        per: str | Unset = UNSET
        if not isinstance(self.per, Unset):
            per = self.per

        summary = self.summary

        period: dict[str, Any] | Unset = UNSET
        if not isinstance(self.period, Unset):
            period = self.period.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if amount is not UNSET:
            field_dict["amount"] = amount
        if per is not UNSET:
            field_dict["per"] = per
        if summary is not UNSET:
            field_dict["summary"] = summary
        if period is not UNSET:
            field_dict["period"] = period

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.renewal_brief_commitments_item_period import (
            RenewalBriefCommitmentsItemPeriod,
        )

        d = dict(src_dict)
        amount = d.pop("amount", UNSET)

        _per = d.pop("per", UNSET)
        per: RenewalBriefCommitmentsItemPer | Unset
        if isinstance(_per, Unset):
            per = UNSET
        else:
            per = check_renewal_brief_commitments_item_per(_per)

        summary = d.pop("summary", UNSET)

        _period = d.pop("period", UNSET)
        period: RenewalBriefCommitmentsItemPeriod | Unset
        if isinstance(_period, Unset):
            period = UNSET
        else:
            period = RenewalBriefCommitmentsItemPeriod.from_dict(_period)

        renewal_brief_commitments_item = cls(
            amount=amount,
            per=per,
            summary=summary,
            period=period,
        )

        renewal_brief_commitments_item.additional_properties = d
        return renewal_brief_commitments_item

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
