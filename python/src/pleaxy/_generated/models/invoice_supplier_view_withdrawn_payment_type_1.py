from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invoice_supplier_view_withdrawn_payment_type_1_payment_method_type import (
    InvoiceSupplierViewWithdrawnPaymentType1PaymentMethodType,
    check_invoice_supplier_view_withdrawn_payment_type_1_payment_method_type,
)
from ..models.invoice_supplier_view_withdrawn_payment_type_1_state import (
    InvoiceSupplierViewWithdrawnPaymentType1State,
    check_invoice_supplier_view_withdrawn_payment_type_1_state,
)
from ..models.invoice_supplier_view_withdrawn_payment_type_1_status import (
    InvoiceSupplierViewWithdrawnPaymentType1Status,
    check_invoice_supplier_view_withdrawn_payment_type_1_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.early_payment_discount_taken import EarlyPaymentDiscountTaken


T = TypeVar("T", bound="InvoiceSupplierViewWithdrawnPaymentType1")


@_attrs_define
class InvoiceSupplierViewWithdrawnPaymentType1:
    """
    Attributes:
        status (InvoiceSupplierViewWithdrawnPaymentType1Status | Unset):
        state (InvoiceSupplierViewWithdrawnPaymentType1State | Unset):
        payment_method_type (InvoiceSupplierViewWithdrawnPaymentType1PaymentMethodType | Unset):
        succeeded_at (str | Unset):
        early_payment_discount (EarlyPaymentDiscountTaken | Unset):
    """

    status: InvoiceSupplierViewWithdrawnPaymentType1Status | Unset = UNSET
    state: InvoiceSupplierViewWithdrawnPaymentType1State | Unset = UNSET
    payment_method_type: (
        InvoiceSupplierViewWithdrawnPaymentType1PaymentMethodType | Unset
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
        status: InvoiceSupplierViewWithdrawnPaymentType1Status | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_invoice_supplier_view_withdrawn_payment_type_1_status(
                _status
            )

        _state = d.pop("state", UNSET)
        state: InvoiceSupplierViewWithdrawnPaymentType1State | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_invoice_supplier_view_withdrawn_payment_type_1_state(_state)

        _payment_method_type = d.pop("paymentMethodType", UNSET)
        payment_method_type: (
            InvoiceSupplierViewWithdrawnPaymentType1PaymentMethodType | Unset
        )
        if isinstance(_payment_method_type, Unset):
            payment_method_type = UNSET
        else:
            payment_method_type = check_invoice_supplier_view_withdrawn_payment_type_1_payment_method_type(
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

        invoice_supplier_view_withdrawn_payment_type_1 = cls(
            status=status,
            state=state,
            payment_method_type=payment_method_type,
            succeeded_at=succeeded_at,
            early_payment_discount=early_payment_discount,
        )

        invoice_supplier_view_withdrawn_payment_type_1.additional_properties = d
        return invoice_supplier_view_withdrawn_payment_type_1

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
