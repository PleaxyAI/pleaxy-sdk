from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.create_supplier_statement_input_date_order import (
    CreateSupplierStatementInputDateOrder,
    check_create_supplier_statement_input_date_order,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateSupplierStatementInput")


@_attrs_define
class CreateSupplierStatementInput:
    """
    Attributes:
        supplier_connection_id (str): The supplier the statement is from: one of the workspace's supplier connections.
        file_name (str): The file's name, as the person chose it.
        csv (str): The statement as CSV text (comma, semicolon or tab separated), a header row first: a document number
            and an amount per row, and where the file has them a date, a due date, a type, an open amount, a currency and a
            description. At most 1,000 rows.
        statement_date (Union[Unset, str]): YYYY-MM-DD the statement is as of. Default: the latest date on its lines,
            else today.
        closing_balance (Union[Unset, float]): The balance the statement says is owed, when it states one. Default: the
            balance the file ends on, else the sum of its lines.
        currency (Union[Unset, str]): ISO 4217. Default: the currency the file names, else the supplier's billing
            currency, else the currency of its invoices here.
        date_order (Union[Unset, CreateSupplierStatementInputDateOrder]): Which way round the file writes dates with
            slashes, when its own dates don't tell (03/04).
    """

    supplier_connection_id: str
    file_name: str
    csv: str
    statement_date: Union[Unset, str] = UNSET
    closing_balance: Union[Unset, float] = UNSET
    currency: Union[Unset, str] = UNSET
    date_order: Union[Unset, CreateSupplierStatementInputDateOrder] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        supplier_connection_id = self.supplier_connection_id

        file_name = self.file_name

        csv = self.csv

        statement_date = self.statement_date

        closing_balance = self.closing_balance

        currency = self.currency

        date_order: Union[Unset, str] = UNSET
        if not isinstance(self.date_order, Unset):
            date_order = self.date_order

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "supplierConnectionId": supplier_connection_id,
                "fileName": file_name,
                "csv": csv,
            }
        )
        if statement_date is not UNSET:
            field_dict["statementDate"] = statement_date
        if closing_balance is not UNSET:
            field_dict["closingBalance"] = closing_balance
        if currency is not UNSET:
            field_dict["currency"] = currency
        if date_order is not UNSET:
            field_dict["dateOrder"] = date_order

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        supplier_connection_id = d.pop("supplierConnectionId")

        file_name = d.pop("fileName")

        csv = d.pop("csv")

        statement_date = d.pop("statementDate", UNSET)

        closing_balance = d.pop("closingBalance", UNSET)

        currency = d.pop("currency", UNSET)

        _date_order = d.pop("dateOrder", UNSET)
        date_order: Union[Unset, CreateSupplierStatementInputDateOrder]
        if isinstance(_date_order, Unset):
            date_order = UNSET
        else:
            date_order = check_create_supplier_statement_input_date_order(_date_order)

        create_supplier_statement_input = cls(
            supplier_connection_id=supplier_connection_id,
            file_name=file_name,
            csv=csv,
            statement_date=statement_date,
            closing_balance=closing_balance,
            currency=currency,
            date_order=date_order,
        )

        create_supplier_statement_input.additional_properties = d
        return create_supplier_statement_input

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
