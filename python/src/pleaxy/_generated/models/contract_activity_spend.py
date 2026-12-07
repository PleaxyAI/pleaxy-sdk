from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractActivitySpend")


@_attrs_define
class ContractActivitySpend:
    """
    Attributes:
        invoiced (Union[Unset, float]):
        currency (Union[Unset, str]):
        cap (Union[Unset, float]):
        tolerance_pct (Union[Unset, float]):
        other_currency_count (Union[Unset, float]):
    """

    invoiced: Union[Unset, float] = UNSET
    currency: Union[Unset, str] = UNSET
    cap: Union[Unset, float] = UNSET
    tolerance_pct: Union[Unset, float] = UNSET
    other_currency_count: Union[Unset, float] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        invoiced = self.invoiced

        currency = self.currency

        cap = self.cap

        tolerance_pct = self.tolerance_pct

        other_currency_count = self.other_currency_count

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoiced is not UNSET:
            field_dict["invoiced"] = invoiced
        if currency is not UNSET:
            field_dict["currency"] = currency
        if cap is not UNSET:
            field_dict["cap"] = cap
        if tolerance_pct is not UNSET:
            field_dict["tolerancePct"] = tolerance_pct
        if other_currency_count is not UNSET:
            field_dict["otherCurrencyCount"] = other_currency_count

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        invoiced = d.pop("invoiced", UNSET)

        currency = d.pop("currency", UNSET)

        cap = d.pop("cap", UNSET)

        tolerance_pct = d.pop("tolerancePct", UNSET)

        other_currency_count = d.pop("otherCurrencyCount", UNSET)

        contract_activity_spend = cls(
            invoiced=invoiced,
            currency=currency,
            cap=cap,
            tolerance_pct=tolerance_pct,
            other_currency_count=other_currency_count,
        )

        contract_activity_spend.additional_properties = d
        return contract_activity_spend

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
