from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
        amount (Union[Unset, float]):
        per (Union[Unset, RenewalBriefCommitmentsItemPer]):
        summary (Union[Unset, str]):
        period (Union[Unset, RenewalBriefCommitmentsItemPeriod]):
    """

    amount: Union[Unset, float] = UNSET
    per: Union[Unset, RenewalBriefCommitmentsItemPer] = UNSET
    summary: Union[Unset, str] = UNSET
    period: Union[Unset, "RenewalBriefCommitmentsItemPeriod"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        amount = self.amount

        per: Union[Unset, str] = UNSET
        if not isinstance(self.per, Unset):
            per = self.per

        summary = self.summary

        period: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.period, Unset):
            period = self.period.to_dict()

        field_dict: Dict[str, Any] = {}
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
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.renewal_brief_commitments_item_period import (
            RenewalBriefCommitmentsItemPeriod,
        )

        d = src_dict.copy()
        amount = d.pop("amount", UNSET)

        _per = d.pop("per", UNSET)
        per: Union[Unset, RenewalBriefCommitmentsItemPer]
        if isinstance(_per, Unset):
            per = UNSET
        else:
            per = check_renewal_brief_commitments_item_per(_per)

        summary = d.pop("summary", UNSET)

        _period = d.pop("period", UNSET)
        period: Union[Unset, RenewalBriefCommitmentsItemPeriod]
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
