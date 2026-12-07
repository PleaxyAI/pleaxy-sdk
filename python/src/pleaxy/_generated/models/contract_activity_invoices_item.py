from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.contract_activity_invoices_item_match_status import (
    ContractActivityInvoicesItemMatchStatus,
    check_contract_activity_invoices_item_match_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractActivityInvoicesItem")


@_attrs_define
class ContractActivityInvoicesItem:
    """
    Attributes:
        id (str):
        po (Union[Unset, str]):
        amount (Union[Unset, float]):
        currency (Union[Unset, str]):
        invoice_date (Union[Unset, str]):
        match_status (Union[Unset, ContractActivityInvoicesItemMatchStatus]):
        paid (Union[Unset, bool]):
        rejected (Union[Unset, bool]):
        linked (Union[Unset, bool]):
        finding_count (Union[Unset, float]):
    """

    id: str
    po: Union[Unset, str] = UNSET
    amount: Union[Unset, float] = UNSET
    currency: Union[Unset, str] = UNSET
    invoice_date: Union[Unset, str] = UNSET
    match_status: Union[Unset, ContractActivityInvoicesItemMatchStatus] = UNSET
    paid: Union[Unset, bool] = UNSET
    rejected: Union[Unset, bool] = UNSET
    linked: Union[Unset, bool] = UNSET
    finding_count: Union[Unset, float] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        id = self.id

        po = self.po

        amount = self.amount

        currency = self.currency

        invoice_date = self.invoice_date

        match_status: Union[Unset, str] = UNSET
        if not isinstance(self.match_status, Unset):
            match_status = self.match_status

        paid = self.paid

        rejected = self.rejected

        linked = self.linked

        finding_count = self.finding_count

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if po is not UNSET:
            field_dict["po"] = po
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if invoice_date is not UNSET:
            field_dict["invoiceDate"] = invoice_date
        if match_status is not UNSET:
            field_dict["matchStatus"] = match_status
        if paid is not UNSET:
            field_dict["paid"] = paid
        if rejected is not UNSET:
            field_dict["rejected"] = rejected
        if linked is not UNSET:
            field_dict["linked"] = linked
        if finding_count is not UNSET:
            field_dict["findingCount"] = finding_count

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        id = d.pop("id")

        po = d.pop("po", UNSET)

        amount = d.pop("amount", UNSET)

        currency = d.pop("currency", UNSET)

        invoice_date = d.pop("invoiceDate", UNSET)

        _match_status = d.pop("matchStatus", UNSET)
        match_status: Union[Unset, ContractActivityInvoicesItemMatchStatus]
        if isinstance(_match_status, Unset):
            match_status = UNSET
        else:
            match_status = check_contract_activity_invoices_item_match_status(
                _match_status
            )

        paid = d.pop("paid", UNSET)

        rejected = d.pop("rejected", UNSET)

        linked = d.pop("linked", UNSET)

        finding_count = d.pop("findingCount", UNSET)

        contract_activity_invoices_item = cls(
            id=id,
            po=po,
            amount=amount,
            currency=currency,
            invoice_date=invoice_date,
            match_status=match_status,
            paid=paid,
            rejected=rejected,
            linked=linked,
            finding_count=finding_count,
        )

        contract_activity_invoices_item.additional_properties = d
        return contract_activity_invoices_item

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
