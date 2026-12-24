from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.create_invoice_result_supplier_invoice_withdrawn_payment_type_0_method import (
    CreateInvoiceResultSupplierInvoiceWithdrawnPaymentType0Method,
    check_create_invoice_result_supplier_invoice_withdrawn_payment_type_0_method,
)
from ..models.create_invoice_result_supplier_invoice_withdrawn_payment_type_0_status import (
    CreateInvoiceResultSupplierInvoiceWithdrawnPaymentType0Status,
    check_create_invoice_result_supplier_invoice_withdrawn_payment_type_0_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_invoice_result_supplier_invoice_withdrawn_payment_type_0_paid_amount import (
        CreateInvoiceResultSupplierInvoiceWithdrawnPaymentType0PaidAmount,
    )
    from ..models.early_payment_discount_taken import EarlyPaymentDiscountTaken
    from ..models.invoice_breakdown_entry import InvoiceBreakdownEntry


T = TypeVar("T", bound="CreateInvoiceResultSupplierInvoiceWithdrawnPaymentType0")


@_attrs_define
class CreateInvoiceResultSupplierInvoiceWithdrawnPaymentType0:
    """
    Attributes:
        withholdings (list[InvoiceBreakdownEntry] | Unset):
        method (CreateInvoiceResultSupplierInvoiceWithdrawnPaymentType0Method | Unset):
        payment_date (str | Unset):
        reference (str | Unset):
        recorded_at (str | Unset):
        advice_version (float | Unset):
        paid_amount (CreateInvoiceResultSupplierInvoiceWithdrawnPaymentType0PaidAmount | Unset):
        early_payment_discount (EarlyPaymentDiscountTaken | Unset):
        status (CreateInvoiceResultSupplierInvoiceWithdrawnPaymentType0Status | Unset):
    """

    withholdings: list[InvoiceBreakdownEntry] | Unset = UNSET
    method: CreateInvoiceResultSupplierInvoiceWithdrawnPaymentType0Method | Unset = (
        UNSET
    )
    payment_date: str | Unset = UNSET
    reference: str | Unset = UNSET
    recorded_at: str | Unset = UNSET
    advice_version: float | Unset = UNSET
    paid_amount: (
        CreateInvoiceResultSupplierInvoiceWithdrawnPaymentType0PaidAmount | Unset
    ) = UNSET
    early_payment_discount: EarlyPaymentDiscountTaken | Unset = UNSET
    status: CreateInvoiceResultSupplierInvoiceWithdrawnPaymentType0Status | Unset = (
        UNSET
    )
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        withholdings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.withholdings, Unset):
            withholdings = []
            for withholdings_item_data in self.withholdings:
                withholdings_item = withholdings_item_data.to_dict()
                withholdings.append(withholdings_item)

        method: str | Unset = UNSET
        if not isinstance(self.method, Unset):
            method = self.method

        payment_date = self.payment_date

        reference = self.reference

        recorded_at = self.recorded_at

        advice_version = self.advice_version

        paid_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.paid_amount, Unset):
            paid_amount = self.paid_amount.to_dict()

        early_payment_discount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.early_payment_discount, Unset):
            early_payment_discount = self.early_payment_discount.to_dict()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if withholdings is not UNSET:
            field_dict["withholdings"] = withholdings
        if method is not UNSET:
            field_dict["method"] = method
        if payment_date is not UNSET:
            field_dict["paymentDate"] = payment_date
        if reference is not UNSET:
            field_dict["reference"] = reference
        if recorded_at is not UNSET:
            field_dict["recordedAt"] = recorded_at
        if advice_version is not UNSET:
            field_dict["adviceVersion"] = advice_version
        if paid_amount is not UNSET:
            field_dict["paidAmount"] = paid_amount
        if early_payment_discount is not UNSET:
            field_dict["earlyPaymentDiscount"] = early_payment_discount
        if status is not UNSET:
            field_dict["status"] = status

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.create_invoice_result_supplier_invoice_withdrawn_payment_type_0_paid_amount import (
            CreateInvoiceResultSupplierInvoiceWithdrawnPaymentType0PaidAmount,
        )
        from ..models.early_payment_discount_taken import EarlyPaymentDiscountTaken
        from ..models.invoice_breakdown_entry import InvoiceBreakdownEntry

        d = dict(src_dict)
        _withholdings = d.pop("withholdings", UNSET)
        withholdings: list[InvoiceBreakdownEntry] | Unset = UNSET
        if _withholdings is not UNSET:
            withholdings = []
            for withholdings_item_data in _withholdings:
                withholdings_item = InvoiceBreakdownEntry.from_dict(
                    withholdings_item_data
                )

                withholdings.append(withholdings_item)

        _method = d.pop("method", UNSET)
        method: CreateInvoiceResultSupplierInvoiceWithdrawnPaymentType0Method | Unset
        if isinstance(_method, Unset):
            method = UNSET
        else:
            method = check_create_invoice_result_supplier_invoice_withdrawn_payment_type_0_method(
                _method
            )

        payment_date = d.pop("paymentDate", UNSET)

        reference = d.pop("reference", UNSET)

        recorded_at = d.pop("recordedAt", UNSET)

        advice_version = d.pop("adviceVersion", UNSET)

        _paid_amount = d.pop("paidAmount", UNSET)
        paid_amount: (
            CreateInvoiceResultSupplierInvoiceWithdrawnPaymentType0PaidAmount | Unset
        )
        if isinstance(_paid_amount, Unset):
            paid_amount = UNSET
        else:
            paid_amount = CreateInvoiceResultSupplierInvoiceWithdrawnPaymentType0PaidAmount.from_dict(
                _paid_amount
            )

        _early_payment_discount = d.pop("earlyPaymentDiscount", UNSET)
        early_payment_discount: EarlyPaymentDiscountTaken | Unset
        if isinstance(_early_payment_discount, Unset):
            early_payment_discount = UNSET
        else:
            early_payment_discount = EarlyPaymentDiscountTaken.from_dict(
                _early_payment_discount
            )

        _status = d.pop("status", UNSET)
        status: CreateInvoiceResultSupplierInvoiceWithdrawnPaymentType0Status | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_create_invoice_result_supplier_invoice_withdrawn_payment_type_0_status(
                _status
            )

        create_invoice_result_supplier_invoice_withdrawn_payment_type_0 = cls(
            withholdings=withholdings,
            method=method,
            payment_date=payment_date,
            reference=reference,
            recorded_at=recorded_at,
            advice_version=advice_version,
            paid_amount=paid_amount,
            early_payment_discount=early_payment_discount,
            status=status,
        )

        create_invoice_result_supplier_invoice_withdrawn_payment_type_0.additional_properties = d
        return create_invoice_result_supplier_invoice_withdrawn_payment_type_0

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
