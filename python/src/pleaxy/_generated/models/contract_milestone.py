from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractMilestone")


@_attrs_define
class ContractMilestone:
    """
    Attributes:
        id (str):
        name (Union[Unset, str]):
        amount (Union[Unset, float]):
        percent (Union[Unset, float]):
        due_date (Union[Unset, str]):
    """

    id: str
    name: Union[Unset, str] = UNSET
    amount: Union[Unset, float] = UNSET
    percent: Union[Unset, float] = UNSET
    due_date: Union[Unset, str] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        id = self.id

        name = self.name

        amount = self.amount

        percent = self.percent

        due_date = self.due_date

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if amount is not UNSET:
            field_dict["amount"] = amount
        if percent is not UNSET:
            field_dict["percent"] = percent
        if due_date is not UNSET:
            field_dict["dueDate"] = due_date

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        id = d.pop("id")

        name = d.pop("name", UNSET)

        amount = d.pop("amount", UNSET)

        percent = d.pop("percent", UNSET)

        due_date = d.pop("dueDate", UNSET)

        contract_milestone = cls(
            id=id,
            name=name,
            amount=amount,
            percent=percent,
            due_date=due_date,
        )

        contract_milestone.additional_properties = d
        return contract_milestone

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
