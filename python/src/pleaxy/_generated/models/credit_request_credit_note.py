from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="CreditRequestCreditNote")


@_attrs_define
class CreditRequestCreditNote:
    """
    Attributes:
        credit_note_id (Union[Unset, str]):
        number (Union[Unset, str]):
        issue_date (Union[Unset, str]):
        amount (Union[Unset, float]):
        answered (Union[Unset, float]):
        linked_at (Union[Unset, str]):
        linked_by_name (Union[Unset, str]):
    """

    credit_note_id: Union[Unset, str] = UNSET
    number: Union[Unset, str] = UNSET
    issue_date: Union[Unset, str] = UNSET
    amount: Union[Unset, float] = UNSET
    answered: Union[Unset, float] = UNSET
    linked_at: Union[Unset, str] = UNSET
    linked_by_name: Union[Unset, str] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        credit_note_id = self.credit_note_id

        number = self.number

        issue_date = self.issue_date

        amount = self.amount

        answered = self.answered

        linked_at = self.linked_at

        linked_by_name = self.linked_by_name

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if credit_note_id is not UNSET:
            field_dict["creditNoteId"] = credit_note_id
        if number is not UNSET:
            field_dict["number"] = number
        if issue_date is not UNSET:
            field_dict["issueDate"] = issue_date
        if amount is not UNSET:
            field_dict["amount"] = amount
        if answered is not UNSET:
            field_dict["answered"] = answered
        if linked_at is not UNSET:
            field_dict["linkedAt"] = linked_at
        if linked_by_name is not UNSET:
            field_dict["linkedByName"] = linked_by_name

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        credit_note_id = d.pop("creditNoteId", UNSET)

        number = d.pop("number", UNSET)

        issue_date = d.pop("issueDate", UNSET)

        amount = d.pop("amount", UNSET)

        answered = d.pop("answered", UNSET)

        linked_at = d.pop("linkedAt", UNSET)

        linked_by_name = d.pop("linkedByName", UNSET)

        credit_request_credit_note = cls(
            credit_note_id=credit_note_id,
            number=number,
            issue_date=issue_date,
            amount=amount,
            answered=answered,
            linked_at=linked_at,
            linked_by_name=linked_by_name,
        )

        credit_request_credit_note.additional_properties = d
        return credit_request_credit_note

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
