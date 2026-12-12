from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.statement_line_kind import StatementLineKind, check_statement_line_kind
from ..types import UNSET, Unset

T = TypeVar("T", bound="StatementLine")


@_attrs_define
class StatementLine:
    """
    Attributes:
        row (Union[Unset, float]):
        kind (Union[Unset, StatementLineKind]):
        number (Union[Unset, str]):
        date (Union[Unset, str]):
        due_date (Union[Unset, str]):
        amount (Union[Unset, float]):
        open_ (Union[Unset, float]):
        currency (Union[Unset, str]):
        description (Union[Unset, str]):
        po_number (Union[Unset, str]):
        page (Union[Unset, float]):
        unsure (Union[Unset, bool]):
    """

    row: Union[Unset, float] = UNSET
    kind: Union[Unset, StatementLineKind] = UNSET
    number: Union[Unset, str] = UNSET
    date: Union[Unset, str] = UNSET
    due_date: Union[Unset, str] = UNSET
    amount: Union[Unset, float] = UNSET
    open_: Union[Unset, float] = UNSET
    currency: Union[Unset, str] = UNSET
    description: Union[Unset, str] = UNSET
    po_number: Union[Unset, str] = UNSET
    page: Union[Unset, float] = UNSET
    unsure: Union[Unset, bool] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        row = self.row

        kind: Union[Unset, str] = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        number = self.number

        date = self.date

        due_date = self.due_date

        amount = self.amount

        open_ = self.open_

        currency = self.currency

        description = self.description

        po_number = self.po_number

        page = self.page

        unsure = self.unsure

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if row is not UNSET:
            field_dict["row"] = row
        if kind is not UNSET:
            field_dict["kind"] = kind
        if number is not UNSET:
            field_dict["number"] = number
        if date is not UNSET:
            field_dict["date"] = date
        if due_date is not UNSET:
            field_dict["dueDate"] = due_date
        if amount is not UNSET:
            field_dict["amount"] = amount
        if open_ is not UNSET:
            field_dict["open"] = open_
        if currency is not UNSET:
            field_dict["currency"] = currency
        if description is not UNSET:
            field_dict["description"] = description
        if po_number is not UNSET:
            field_dict["poNumber"] = po_number
        if page is not UNSET:
            field_dict["page"] = page
        if unsure is not UNSET:
            field_dict["unsure"] = unsure

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        row = d.pop("row", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: Union[Unset, StatementLineKind]
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_statement_line_kind(_kind)

        number = d.pop("number", UNSET)

        date = d.pop("date", UNSET)

        due_date = d.pop("dueDate", UNSET)

        amount = d.pop("amount", UNSET)

        open_ = d.pop("open", UNSET)

        currency = d.pop("currency", UNSET)

        description = d.pop("description", UNSET)

        po_number = d.pop("poNumber", UNSET)

        page = d.pop("page", UNSET)

        unsure = d.pop("unsure", UNSET)

        statement_line = cls(
            row=row,
            kind=kind,
            number=number,
            date=date,
            due_date=due_date,
            amount=amount,
            open_=open_,
            currency=currency,
            description=description,
            po_number=po_number,
            page=page,
            unsure=unsure,
        )

        statement_line.additional_properties = d
        return statement_line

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
