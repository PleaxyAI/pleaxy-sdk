from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.renewal_brief_spend_months_item import RenewalBriefSpendMonthsItem


T = TypeVar("T", bound="RenewalBriefSpend")


@_attrs_define
class RenewalBriefSpend:
    """
    Attributes:
        currency (Union[Unset, str]):
        invoiced (Union[Unset, float]):
        cap (Union[Unset, float]):
        cap_used_percent (Union[Unset, float]):
        other_currency_count (Union[Unset, float]):
        months (Union[Unset, List['RenewalBriefSpendMonthsItem']]):
    """

    currency: Union[Unset, str] = UNSET
    invoiced: Union[Unset, float] = UNSET
    cap: Union[Unset, float] = UNSET
    cap_used_percent: Union[Unset, float] = UNSET
    other_currency_count: Union[Unset, float] = UNSET
    months: Union[Unset, List["RenewalBriefSpendMonthsItem"]] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        currency = self.currency

        invoiced = self.invoiced

        cap = self.cap

        cap_used_percent = self.cap_used_percent

        other_currency_count = self.other_currency_count

        months: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.months, Unset):
            months = []
            for months_item_data in self.months:
                months_item = months_item_data.to_dict()
                months.append(months_item)

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if currency is not UNSET:
            field_dict["currency"] = currency
        if invoiced is not UNSET:
            field_dict["invoiced"] = invoiced
        if cap is not UNSET:
            field_dict["cap"] = cap
        if cap_used_percent is not UNSET:
            field_dict["capUsedPercent"] = cap_used_percent
        if other_currency_count is not UNSET:
            field_dict["otherCurrencyCount"] = other_currency_count
        if months is not UNSET:
            field_dict["months"] = months

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.renewal_brief_spend_months_item import RenewalBriefSpendMonthsItem

        d = src_dict.copy()
        currency = d.pop("currency", UNSET)

        invoiced = d.pop("invoiced", UNSET)

        cap = d.pop("cap", UNSET)

        cap_used_percent = d.pop("capUsedPercent", UNSET)

        other_currency_count = d.pop("otherCurrencyCount", UNSET)

        months = []
        _months = d.pop("months", UNSET)
        for months_item_data in _months or []:
            months_item = RenewalBriefSpendMonthsItem.from_dict(months_item_data)

            months.append(months_item)

        renewal_brief_spend = cls(
            currency=currency,
            invoiced=invoiced,
            cap=cap,
            cap_used_percent=cap_used_percent,
            other_currency_count=other_currency_count,
            months=months,
        )

        renewal_brief_spend.additional_properties = d
        return renewal_brief_spend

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
