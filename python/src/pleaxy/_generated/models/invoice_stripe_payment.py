from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invoice_stripe_payment_payment_method_type import (
    InvoiceStripePaymentPaymentMethodType,
    check_invoice_stripe_payment_payment_method_type,
)
from ..models.invoice_stripe_payment_state import (
    InvoiceStripePaymentState,
    check_invoice_stripe_payment_state,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.early_payment_discount_taken import EarlyPaymentDiscountTaken


T = TypeVar("T", bound="InvoiceStripePayment")


@_attrs_define
class InvoiceStripePayment:
    """
    Attributes:
        account_id (str | Unset):
        checkout_session_id (str | Unset):
        checkout_expires_at (str | Unset):
        fee_cents (float | Unset):
        total_cents (float | Unset):
        state (InvoiceStripePaymentState | Unset):
        payment_intent_id (str | Unset):
        payment_method_type (InvoiceStripePaymentPaymentMethodType | Unset):
        started_at (str | Unset):
        started_by (str | Unset):
        started_by_name (str | Unset):
        succeeded_at (str | Unset):
        early_payment_discount (EarlyPaymentDiscountTaken | Unset):
        initiated_date (str | Unset):
    """

    account_id: str | Unset = UNSET
    checkout_session_id: str | Unset = UNSET
    checkout_expires_at: str | Unset = UNSET
    fee_cents: float | Unset = UNSET
    total_cents: float | Unset = UNSET
    state: InvoiceStripePaymentState | Unset = UNSET
    payment_intent_id: str | Unset = UNSET
    payment_method_type: InvoiceStripePaymentPaymentMethodType | Unset = UNSET
    started_at: str | Unset = UNSET
    started_by: str | Unset = UNSET
    started_by_name: str | Unset = UNSET
    succeeded_at: str | Unset = UNSET
    early_payment_discount: EarlyPaymentDiscountTaken | Unset = UNSET
    initiated_date: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        account_id = self.account_id

        checkout_session_id = self.checkout_session_id

        checkout_expires_at = self.checkout_expires_at

        fee_cents = self.fee_cents

        total_cents = self.total_cents

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        payment_intent_id = self.payment_intent_id

        payment_method_type: str | Unset = UNSET
        if not isinstance(self.payment_method_type, Unset):
            payment_method_type = self.payment_method_type

        started_at = self.started_at

        started_by = self.started_by

        started_by_name = self.started_by_name

        succeeded_at = self.succeeded_at

        early_payment_discount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.early_payment_discount, Unset):
            early_payment_discount = self.early_payment_discount.to_dict()

        initiated_date = self.initiated_date

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if account_id is not UNSET:
            field_dict["accountId"] = account_id
        if checkout_session_id is not UNSET:
            field_dict["checkoutSessionId"] = checkout_session_id
        if checkout_expires_at is not UNSET:
            field_dict["checkoutExpiresAt"] = checkout_expires_at
        if fee_cents is not UNSET:
            field_dict["feeCents"] = fee_cents
        if total_cents is not UNSET:
            field_dict["totalCents"] = total_cents
        if state is not UNSET:
            field_dict["state"] = state
        if payment_intent_id is not UNSET:
            field_dict["paymentIntentId"] = payment_intent_id
        if payment_method_type is not UNSET:
            field_dict["paymentMethodType"] = payment_method_type
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if started_by is not UNSET:
            field_dict["startedBy"] = started_by
        if started_by_name is not UNSET:
            field_dict["startedByName"] = started_by_name
        if succeeded_at is not UNSET:
            field_dict["succeededAt"] = succeeded_at
        if early_payment_discount is not UNSET:
            field_dict["earlyPaymentDiscount"] = early_payment_discount
        if initiated_date is not UNSET:
            field_dict["initiatedDate"] = initiated_date

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.early_payment_discount_taken import EarlyPaymentDiscountTaken

        d = dict(src_dict)
        account_id = d.pop("accountId", UNSET)

        checkout_session_id = d.pop("checkoutSessionId", UNSET)

        checkout_expires_at = d.pop("checkoutExpiresAt", UNSET)

        fee_cents = d.pop("feeCents", UNSET)

        total_cents = d.pop("totalCents", UNSET)

        _state = d.pop("state", UNSET)
        state: InvoiceStripePaymentState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_invoice_stripe_payment_state(_state)

        payment_intent_id = d.pop("paymentIntentId", UNSET)

        _payment_method_type = d.pop("paymentMethodType", UNSET)
        payment_method_type: InvoiceStripePaymentPaymentMethodType | Unset
        if isinstance(_payment_method_type, Unset):
            payment_method_type = UNSET
        else:
            payment_method_type = check_invoice_stripe_payment_payment_method_type(
                _payment_method_type
            )

        started_at = d.pop("startedAt", UNSET)

        started_by = d.pop("startedBy", UNSET)

        started_by_name = d.pop("startedByName", UNSET)

        succeeded_at = d.pop("succeededAt", UNSET)

        _early_payment_discount = d.pop("earlyPaymentDiscount", UNSET)
        early_payment_discount: EarlyPaymentDiscountTaken | Unset
        if isinstance(_early_payment_discount, Unset):
            early_payment_discount = UNSET
        else:
            early_payment_discount = EarlyPaymentDiscountTaken.from_dict(
                _early_payment_discount
            )

        initiated_date = d.pop("initiatedDate", UNSET)

        invoice_stripe_payment = cls(
            account_id=account_id,
            checkout_session_id=checkout_session_id,
            checkout_expires_at=checkout_expires_at,
            fee_cents=fee_cents,
            total_cents=total_cents,
            state=state,
            payment_intent_id=payment_intent_id,
            payment_method_type=payment_method_type,
            started_at=started_at,
            started_by=started_by,
            started_by_name=started_by_name,
            succeeded_at=succeeded_at,
            early_payment_discount=early_payment_discount,
            initiated_date=initiated_date,
        )

        invoice_stripe_payment.additional_properties = d
        return invoice_stripe_payment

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
