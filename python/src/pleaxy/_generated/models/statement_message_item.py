from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.statement_message_item_kind import (
    StatementMessageItemKind,
    check_statement_message_item_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="StatementMessageItem")


@_attrs_define
class StatementMessageItem:
    """
    Attributes:
        number (Union[Unset, str]):
        kind (Union[Unset, StatementMessageItemKind]):
        date (Union[Unset, str]):
        amount (Union[Unset, float]):
        reference (Union[Unset, str]):
    """

    number: Union[Unset, str] = UNSET
    kind: Union[Unset, StatementMessageItemKind] = UNSET
    date: Union[Unset, str] = UNSET
    amount: Union[Unset, float] = UNSET
    reference: Union[Unset, str] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        number = self.number

        kind: Union[Unset, str] = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        date = self.date

        amount = self.amount

        reference = self.reference

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if number is not UNSET:
            field_dict["number"] = number
        if kind is not UNSET:
            field_dict["kind"] = kind
        if date is not UNSET:
            field_dict["date"] = date
        if amount is not UNSET:
            field_dict["amount"] = amount
        if reference is not UNSET:
            field_dict["reference"] = reference

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        number = d.pop("number", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: Union[Unset, StatementMessageItemKind]
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_statement_message_item_kind(_kind)

        date = d.pop("date", UNSET)

        amount = d.pop("amount", UNSET)

        reference = d.pop("reference", UNSET)

        statement_message_item = cls(
            number=number,
            kind=kind,
            date=date,
            amount=amount,
            reference=reference,
        )

        statement_message_item.additional_properties = d
        return statement_message_item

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
