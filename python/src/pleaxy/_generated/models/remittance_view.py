from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.remittance_view_status import (
    RemittanceViewStatus,
    check_remittance_view_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.remittance_view_amount_due import RemittanceViewAmountDue
    from ..models.remittance_view_payment import RemittanceViewPayment
    from ..models.remittance_view_remittances_item import RemittanceViewRemittancesItem


T = TypeVar("T", bound="RemittanceView")


@_attrs_define
class RemittanceView:
    """
    Attributes:
        invoice_id (str | Unset):
        invoice_number (str | Unset):
        buyer_workspace_id (str | Unset):
        purchase_order_id (str | Unset):
        status (RemittanceViewStatus | Unset):
        failed_at (str | Unset):
        paid (bool | Unset):
        paid_at (str | Unset):
        amount_due (RemittanceViewAmountDue | Unset):
        payment (RemittanceViewPayment | Unset):
        remittances (list[RemittanceViewRemittancesItem] | Unset):
    """

    invoice_id: str | Unset = UNSET
    invoice_number: str | Unset = UNSET
    buyer_workspace_id: str | Unset = UNSET
    purchase_order_id: str | Unset = UNSET
    status: RemittanceViewStatus | Unset = UNSET
    failed_at: str | Unset = UNSET
    paid: bool | Unset = UNSET
    paid_at: str | Unset = UNSET
    amount_due: RemittanceViewAmountDue | Unset = UNSET
    payment: RemittanceViewPayment | Unset = UNSET
    remittances: list[RemittanceViewRemittancesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoice_id = self.invoice_id

        invoice_number = self.invoice_number

        buyer_workspace_id = self.buyer_workspace_id

        purchase_order_id = self.purchase_order_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        failed_at = self.failed_at

        paid = self.paid

        paid_at = self.paid_at

        amount_due: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amount_due, Unset):
            amount_due = self.amount_due.to_dict()

        payment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment, Unset):
            payment = self.payment.to_dict()

        remittances: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.remittances, Unset):
            remittances = []
            for remittances_item_data in self.remittances:
                remittances_item = remittances_item_data.to_dict()
                remittances.append(remittances_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if invoice_number is not UNSET:
            field_dict["invoiceNumber"] = invoice_number
        if buyer_workspace_id is not UNSET:
            field_dict["buyerWorkspaceId"] = buyer_workspace_id
        if purchase_order_id is not UNSET:
            field_dict["purchaseOrderId"] = purchase_order_id
        if status is not UNSET:
            field_dict["status"] = status
        if failed_at is not UNSET:
            field_dict["failedAt"] = failed_at
        if paid is not UNSET:
            field_dict["paid"] = paid
        if paid_at is not UNSET:
            field_dict["paidAt"] = paid_at
        if amount_due is not UNSET:
            field_dict["amountDue"] = amount_due
        if payment is not UNSET:
            field_dict["payment"] = payment
        if remittances is not UNSET:
            field_dict["remittances"] = remittances

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.remittance_view_amount_due import RemittanceViewAmountDue
        from ..models.remittance_view_payment import RemittanceViewPayment
        from ..models.remittance_view_remittances_item import (
            RemittanceViewRemittancesItem,
        )

        d = dict(src_dict)
        invoice_id = d.pop("invoiceId", UNSET)

        invoice_number = d.pop("invoiceNumber", UNSET)

        buyer_workspace_id = d.pop("buyerWorkspaceId", UNSET)

        purchase_order_id = d.pop("purchaseOrderId", UNSET)

        _status = d.pop("status", UNSET)
        status: RemittanceViewStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_remittance_view_status(_status)

        failed_at = d.pop("failedAt", UNSET)

        paid = d.pop("paid", UNSET)

        paid_at = d.pop("paidAt", UNSET)

        _amount_due = d.pop("amountDue", UNSET)
        amount_due: RemittanceViewAmountDue | Unset
        if isinstance(_amount_due, Unset):
            amount_due = UNSET
        else:
            amount_due = RemittanceViewAmountDue.from_dict(_amount_due)

        _payment = d.pop("payment", UNSET)
        payment: RemittanceViewPayment | Unset
        if isinstance(_payment, Unset):
            payment = UNSET
        else:
            payment = RemittanceViewPayment.from_dict(_payment)

        _remittances = d.pop("remittances", UNSET)
        remittances: list[RemittanceViewRemittancesItem] | Unset = UNSET
        if _remittances is not UNSET:
            remittances = []
            for remittances_item_data in _remittances:
                remittances_item = RemittanceViewRemittancesItem.from_dict(
                    remittances_item_data
                )

                remittances.append(remittances_item)

        remittance_view = cls(
            invoice_id=invoice_id,
            invoice_number=invoice_number,
            buyer_workspace_id=buyer_workspace_id,
            purchase_order_id=purchase_order_id,
            status=status,
            failed_at=failed_at,
            paid=paid,
            paid_at=paid_at,
            amount_due=amount_due,
            payment=payment,
            remittances=remittances,
        )

        remittance_view.additional_properties = d
        return remittance_view

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
