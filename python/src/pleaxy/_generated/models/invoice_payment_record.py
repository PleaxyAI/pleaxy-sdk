from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invoice_payment_record_method import (
    InvoicePaymentRecordMethod,
    check_invoice_payment_record_method,
)
from ..models.invoice_payment_record_status import (
    InvoicePaymentRecordStatus,
    check_invoice_payment_record_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.early_payment_discount_taken import EarlyPaymentDiscountTaken
    from ..models.invoice_breakdown_entry import InvoiceBreakdownEntry
    from ..models.invoice_payment_record_bank_file import InvoicePaymentRecordBankFile
    from ..models.invoice_payment_record_paid_amount import (
        InvoicePaymentRecordPaidAmount,
    )
    from ..models.invoice_stripe_payment import InvoiceStripePayment


T = TypeVar("T", bound="InvoicePaymentRecord")


@_attrs_define
class InvoicePaymentRecord:
    """
    Attributes:
        status (InvoicePaymentRecordStatus | Unset):
        stripe (InvoiceStripePayment | Unset):
        export_id (str | Unset):
        exported_at (str | Unset):
        exported_by (str | Unset):
        exported_by_name (str | Unset):
        bank_file (InvoicePaymentRecordBankFile | Unset):
        method (InvoicePaymentRecordMethod | Unset):
        payment_date (str | Unset):
        reference (str | Unset):
        recorded_at (str | Unset):
        recorded_by (str | Unset):
        recorded_by_name (str | Unset):
        advice_version (float | Unset):
        paid_amount (InvoicePaymentRecordPaidAmount | Unset):
        withholdings (list[InvoiceBreakdownEntry] | Unset):
        early_payment_discount (EarlyPaymentDiscountTaken | Unset):
        scheduled_payment_date (str | Unset):
    """

    status: InvoicePaymentRecordStatus | Unset = UNSET
    stripe: InvoiceStripePayment | Unset = UNSET
    export_id: str | Unset = UNSET
    exported_at: str | Unset = UNSET
    exported_by: str | Unset = UNSET
    exported_by_name: str | Unset = UNSET
    bank_file: InvoicePaymentRecordBankFile | Unset = UNSET
    method: InvoicePaymentRecordMethod | Unset = UNSET
    payment_date: str | Unset = UNSET
    reference: str | Unset = UNSET
    recorded_at: str | Unset = UNSET
    recorded_by: str | Unset = UNSET
    recorded_by_name: str | Unset = UNSET
    advice_version: float | Unset = UNSET
    paid_amount: InvoicePaymentRecordPaidAmount | Unset = UNSET
    withholdings: list[InvoiceBreakdownEntry] | Unset = UNSET
    early_payment_discount: EarlyPaymentDiscountTaken | Unset = UNSET
    scheduled_payment_date: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        stripe: dict[str, Any] | Unset = UNSET
        if not isinstance(self.stripe, Unset):
            stripe = self.stripe.to_dict()

        export_id = self.export_id

        exported_at = self.exported_at

        exported_by = self.exported_by

        exported_by_name = self.exported_by_name

        bank_file: dict[str, Any] | Unset = UNSET
        if not isinstance(self.bank_file, Unset):
            bank_file = self.bank_file.to_dict()

        method: str | Unset = UNSET
        if not isinstance(self.method, Unset):
            method = self.method

        payment_date = self.payment_date

        reference = self.reference

        recorded_at = self.recorded_at

        recorded_by = self.recorded_by

        recorded_by_name = self.recorded_by_name

        advice_version = self.advice_version

        paid_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.paid_amount, Unset):
            paid_amount = self.paid_amount.to_dict()

        withholdings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.withholdings, Unset):
            withholdings = []
            for withholdings_item_data in self.withholdings:
                withholdings_item = withholdings_item_data.to_dict()
                withholdings.append(withholdings_item)

        early_payment_discount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.early_payment_discount, Unset):
            early_payment_discount = self.early_payment_discount.to_dict()

        scheduled_payment_date = self.scheduled_payment_date

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if stripe is not UNSET:
            field_dict["stripe"] = stripe
        if export_id is not UNSET:
            field_dict["exportId"] = export_id
        if exported_at is not UNSET:
            field_dict["exportedAt"] = exported_at
        if exported_by is not UNSET:
            field_dict["exportedBy"] = exported_by
        if exported_by_name is not UNSET:
            field_dict["exportedByName"] = exported_by_name
        if bank_file is not UNSET:
            field_dict["bankFile"] = bank_file
        if method is not UNSET:
            field_dict["method"] = method
        if payment_date is not UNSET:
            field_dict["paymentDate"] = payment_date
        if reference is not UNSET:
            field_dict["reference"] = reference
        if recorded_at is not UNSET:
            field_dict["recordedAt"] = recorded_at
        if recorded_by is not UNSET:
            field_dict["recordedBy"] = recorded_by
        if recorded_by_name is not UNSET:
            field_dict["recordedByName"] = recorded_by_name
        if advice_version is not UNSET:
            field_dict["adviceVersion"] = advice_version
        if paid_amount is not UNSET:
            field_dict["paidAmount"] = paid_amount
        if withholdings is not UNSET:
            field_dict["withholdings"] = withholdings
        if early_payment_discount is not UNSET:
            field_dict["earlyPaymentDiscount"] = early_payment_discount
        if scheduled_payment_date is not UNSET:
            field_dict["scheduledPaymentDate"] = scheduled_payment_date

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.early_payment_discount_taken import EarlyPaymentDiscountTaken
        from ..models.invoice_breakdown_entry import InvoiceBreakdownEntry
        from ..models.invoice_payment_record_bank_file import (
            InvoicePaymentRecordBankFile,
        )
        from ..models.invoice_payment_record_paid_amount import (
            InvoicePaymentRecordPaidAmount,
        )
        from ..models.invoice_stripe_payment import InvoiceStripePayment

        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: InvoicePaymentRecordStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_invoice_payment_record_status(_status)

        _stripe = d.pop("stripe", UNSET)
        stripe: InvoiceStripePayment | Unset
        if isinstance(_stripe, Unset):
            stripe = UNSET
        else:
            stripe = InvoiceStripePayment.from_dict(_stripe)

        export_id = d.pop("exportId", UNSET)

        exported_at = d.pop("exportedAt", UNSET)

        exported_by = d.pop("exportedBy", UNSET)

        exported_by_name = d.pop("exportedByName", UNSET)

        _bank_file = d.pop("bankFile", UNSET)
        bank_file: InvoicePaymentRecordBankFile | Unset
        if isinstance(_bank_file, Unset):
            bank_file = UNSET
        else:
            bank_file = InvoicePaymentRecordBankFile.from_dict(_bank_file)

        _method = d.pop("method", UNSET)
        method: InvoicePaymentRecordMethod | Unset
        if isinstance(_method, Unset):
            method = UNSET
        else:
            method = check_invoice_payment_record_method(_method)

        payment_date = d.pop("paymentDate", UNSET)

        reference = d.pop("reference", UNSET)

        recorded_at = d.pop("recordedAt", UNSET)

        recorded_by = d.pop("recordedBy", UNSET)

        recorded_by_name = d.pop("recordedByName", UNSET)

        advice_version = d.pop("adviceVersion", UNSET)

        _paid_amount = d.pop("paidAmount", UNSET)
        paid_amount: InvoicePaymentRecordPaidAmount | Unset
        if isinstance(_paid_amount, Unset):
            paid_amount = UNSET
        else:
            paid_amount = InvoicePaymentRecordPaidAmount.from_dict(_paid_amount)

        _withholdings = d.pop("withholdings", UNSET)
        withholdings: list[InvoiceBreakdownEntry] | Unset = UNSET
        if _withholdings is not UNSET:
            withholdings = []
            for withholdings_item_data in _withholdings:
                withholdings_item = InvoiceBreakdownEntry.from_dict(
                    withholdings_item_data
                )

                withholdings.append(withholdings_item)

        _early_payment_discount = d.pop("earlyPaymentDiscount", UNSET)
        early_payment_discount: EarlyPaymentDiscountTaken | Unset
        if isinstance(_early_payment_discount, Unset):
            early_payment_discount = UNSET
        else:
            early_payment_discount = EarlyPaymentDiscountTaken.from_dict(
                _early_payment_discount
            )

        scheduled_payment_date = d.pop("scheduledPaymentDate", UNSET)

        invoice_payment_record = cls(
            status=status,
            stripe=stripe,
            export_id=export_id,
            exported_at=exported_at,
            exported_by=exported_by,
            exported_by_name=exported_by_name,
            bank_file=bank_file,
            method=method,
            payment_date=payment_date,
            reference=reference,
            recorded_at=recorded_at,
            recorded_by=recorded_by,
            recorded_by_name=recorded_by_name,
            advice_version=advice_version,
            paid_amount=paid_amount,
            withholdings=withholdings,
            early_payment_discount=early_payment_discount,
            scheduled_payment_date=scheduled_payment_date,
        )

        invoice_payment_record.additional_properties = d
        return invoice_payment_record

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
