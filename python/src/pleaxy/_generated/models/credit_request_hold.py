from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.credit_request_hold_ending import (
    CreditRequestHoldEnding,
    check_credit_request_hold_ending,
)
from ..models.credit_request_hold_state import (
    CreditRequestHoldState,
    check_credit_request_hold_state,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.credit_request_hold_debit_notes_item import (
        CreditRequestHoldDebitNotesItem,
    )


T = TypeVar("T", bound="CreditRequestHold")


@_attrs_define
class CreditRequestHold:
    """
    Attributes:
        invoice_id (Union[Unset, str]):
        external_invoice_number (Union[Unset, str]):
        currency (Union[Unset, str]):
        amount (Union[Unset, float]):
        held (Union[Unset, float]):
        state (Union[Unset, CreditRequestHoldState]):
        ending (Union[Unset, CreditRequestHoldEnding]):
        debit_notes (Union[Unset, List['CreditRequestHoldDebitNotesItem']]):
    """

    invoice_id: Union[Unset, str] = UNSET
    external_invoice_number: Union[Unset, str] = UNSET
    currency: Union[Unset, str] = UNSET
    amount: Union[Unset, float] = UNSET
    held: Union[Unset, float] = UNSET
    state: Union[Unset, CreditRequestHoldState] = UNSET
    ending: Union[Unset, CreditRequestHoldEnding] = UNSET
    debit_notes: Union[Unset, List["CreditRequestHoldDebitNotesItem"]] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        invoice_id = self.invoice_id

        external_invoice_number = self.external_invoice_number

        currency = self.currency

        amount = self.amount

        held = self.held

        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        ending: Union[Unset, str] = UNSET
        if not isinstance(self.ending, Unset):
            ending = self.ending

        debit_notes: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.debit_notes, Unset):
            debit_notes = []
            for debit_notes_item_data in self.debit_notes:
                debit_notes_item = debit_notes_item_data.to_dict()
                debit_notes.append(debit_notes_item)

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if external_invoice_number is not UNSET:
            field_dict["externalInvoiceNumber"] = external_invoice_number
        if currency is not UNSET:
            field_dict["currency"] = currency
        if amount is not UNSET:
            field_dict["amount"] = amount
        if held is not UNSET:
            field_dict["held"] = held
        if state is not UNSET:
            field_dict["state"] = state
        if ending is not UNSET:
            field_dict["ending"] = ending
        if debit_notes is not UNSET:
            field_dict["debitNotes"] = debit_notes

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.credit_request_hold_debit_notes_item import (
            CreditRequestHoldDebitNotesItem,
        )

        d = src_dict.copy()
        invoice_id = d.pop("invoiceId", UNSET)

        external_invoice_number = d.pop("externalInvoiceNumber", UNSET)

        currency = d.pop("currency", UNSET)

        amount = d.pop("amount", UNSET)

        held = d.pop("held", UNSET)

        _state = d.pop("state", UNSET)
        state: Union[Unset, CreditRequestHoldState]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_credit_request_hold_state(_state)

        _ending = d.pop("ending", UNSET)
        ending: Union[Unset, CreditRequestHoldEnding]
        if isinstance(_ending, Unset):
            ending = UNSET
        else:
            ending = check_credit_request_hold_ending(_ending)

        debit_notes = []
        _debit_notes = d.pop("debitNotes", UNSET)
        for debit_notes_item_data in _debit_notes or []:
            debit_notes_item = CreditRequestHoldDebitNotesItem.from_dict(
                debit_notes_item_data
            )

            debit_notes.append(debit_notes_item)

        credit_request_hold = cls(
            invoice_id=invoice_id,
            external_invoice_number=external_invoice_number,
            currency=currency,
            amount=amount,
            held=held,
            state=state,
            ending=ending,
            debit_notes=debit_notes,
        )

        credit_request_hold.additional_properties = d
        return credit_request_hold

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
