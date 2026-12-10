from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RenewalBriefSavingsItem")


@_attrs_define
class RenewalBriefSavingsItem:
    """
    Attributes:
        currency (Union[Unset, str]):
        stopped (Union[Unset, float]):
        recovered (Union[Unset, float]):
        early_payment (Union[Unset, float]):
        saved (Union[Unset, float]):
    """

    currency: Union[Unset, str] = UNSET
    stopped: Union[Unset, float] = UNSET
    recovered: Union[Unset, float] = UNSET
    early_payment: Union[Unset, float] = UNSET
    saved: Union[Unset, float] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        currency = self.currency

        stopped = self.stopped

        recovered = self.recovered

        early_payment = self.early_payment

        saved = self.saved

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if currency is not UNSET:
            field_dict["currency"] = currency
        if stopped is not UNSET:
            field_dict["stopped"] = stopped
        if recovered is not UNSET:
            field_dict["recovered"] = recovered
        if early_payment is not UNSET:
            field_dict["earlyPayment"] = early_payment
        if saved is not UNSET:
            field_dict["saved"] = saved

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        currency = d.pop("currency", UNSET)

        stopped = d.pop("stopped", UNSET)

        recovered = d.pop("recovered", UNSET)

        early_payment = d.pop("earlyPayment", UNSET)

        saved = d.pop("saved", UNSET)

        renewal_brief_savings_item = cls(
            currency=currency,
            stopped=stopped,
            recovered=recovered,
            early_payment=early_payment,
            saved=saved,
        )

        renewal_brief_savings_item.additional_properties = d
        return renewal_brief_savings_item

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
