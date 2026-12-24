from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.list_invoices_item_supplier_invoice_withdrawn_payment_type_1_payment_method_type import (
    ListInvoicesItemSupplierInvoiceWithdrawnPaymentType1PaymentMethodType,
    check_list_invoices_item_supplier_invoice_withdrawn_payment_type_1_payment_method_type,
)
from ..models.list_invoices_item_supplier_invoice_withdrawn_payment_type_1_state import (
    ListInvoicesItemSupplierInvoiceWithdrawnPaymentType1State,
    check_list_invoices_item_supplier_invoice_withdrawn_payment_type_1_state,
)
from ..models.list_invoices_item_supplier_invoice_withdrawn_payment_type_1_status import (
    ListInvoicesItemSupplierInvoiceWithdrawnPaymentType1Status,
    check_list_invoices_item_supplier_invoice_withdrawn_payment_type_1_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.early_payment_discount_taken import EarlyPaymentDiscountTaken


T = TypeVar("T", bound="ListInvoicesItemSupplierInvoiceWithdrawnPaymentType1")


@_attrs_define
class ListInvoicesItemSupplierInvoiceWithdrawnPaymentType1:
    """
    Attributes:
        status (ListInvoicesItemSupplierInvoiceWithdrawnPaymentType1Status | Unset):
        state (ListInvoicesItemSupplierInvoiceWithdrawnPaymentType1State | Unset):
        payment_method_type (ListInvoicesItemSupplierInvoiceWithdrawnPaymentType1PaymentMethodType | Unset):
        succeeded_at (str | Unset):
        early_payment_discount (EarlyPaymentDiscountTaken | Unset):
    """

    status: ListInvoicesItemSupplierInvoiceWithdrawnPaymentType1Status | Unset = UNSET
    state: ListInvoicesItemSupplierInvoiceWithdrawnPaymentType1State | Unset = UNSET
    payment_method_type: (
        ListInvoicesItemSupplierInvoiceWithdrawnPaymentType1PaymentMethodType | Unset
    ) = UNSET
    succeeded_at: str | Unset = UNSET
    early_payment_discount: EarlyPaymentDiscountTaken | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        payment_method_type: str | Unset = UNSET
        if not isinstance(self.payment_method_type, Unset):
            payment_method_type = self.payment_method_type

        succeeded_at = self.succeeded_at

        early_payment_discount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.early_payment_discount, Unset):
            early_payment_discount = self.early_payment_discount.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if state is not UNSET:
            field_dict["state"] = state
        if payment_method_type is not UNSET:
            field_dict["paymentMethodType"] = payment_method_type
        if succeeded_at is not UNSET:
            field_dict["succeededAt"] = succeeded_at
        if early_payment_discount is not UNSET:
            field_dict["earlyPaymentDiscount"] = early_payment_discount

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.early_payment_discount_taken import EarlyPaymentDiscountTaken

        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: ListInvoicesItemSupplierInvoiceWithdrawnPaymentType1Status | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_list_invoices_item_supplier_invoice_withdrawn_payment_type_1_status(
                _status
            )

        _state = d.pop("state", UNSET)
        state: ListInvoicesItemSupplierInvoiceWithdrawnPaymentType1State | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_list_invoices_item_supplier_invoice_withdrawn_payment_type_1_state(
                _state
            )

        _payment_method_type = d.pop("paymentMethodType", UNSET)
        payment_method_type: (
            ListInvoicesItemSupplierInvoiceWithdrawnPaymentType1PaymentMethodType
            | Unset
        )
        if isinstance(_payment_method_type, Unset):
            payment_method_type = UNSET
        else:
            payment_method_type = check_list_invoices_item_supplier_invoice_withdrawn_payment_type_1_payment_method_type(
                _payment_method_type
            )

        succeeded_at = d.pop("succeededAt", UNSET)

        _early_payment_discount = d.pop("earlyPaymentDiscount", UNSET)
        early_payment_discount: EarlyPaymentDiscountTaken | Unset
        if isinstance(_early_payment_discount, Unset):
            early_payment_discount = UNSET
        else:
            early_payment_discount = EarlyPaymentDiscountTaken.from_dict(
                _early_payment_discount
            )

        list_invoices_item_supplier_invoice_withdrawn_payment_type_1 = cls(
            status=status,
            state=state,
            payment_method_type=payment_method_type,
            succeeded_at=succeeded_at,
            early_payment_discount=early_payment_discount,
        )

        list_invoices_item_supplier_invoice_withdrawn_payment_type_1.additional_properties = d
        return list_invoices_item_supplier_invoice_withdrawn_payment_type_1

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
