from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.record_payment_input_method import (
    RecordPaymentInputMethod,
    check_record_payment_input_method,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.breakdown_entry_input import BreakdownEntryInput
    from ..models.send_remittance_input import SendRemittanceInput


T = TypeVar("T", bound="RecordPaymentInput")


@_attrs_define
class RecordPaymentInput:
    """
    Attributes:
        method (RecordPaymentInputMethod):
        payment_date (str):
        reference (str):
        amount (float | Unset):
        currency (str | Unset):
        rate (float | Unset):
        rate_date (str | Unset):
        withholdings (list[BreakdownEntryInput] | Unset):
        early_payment_discount (bool | Unset):
        remittance (SendRemittanceInput | Unset):
        confirm_replaced (bool | Unset):
    """

    method: RecordPaymentInputMethod
    payment_date: str
    reference: str
    amount: float | Unset = UNSET
    currency: str | Unset = UNSET
    rate: float | Unset = UNSET
    rate_date: str | Unset = UNSET
    withholdings: list[BreakdownEntryInput] | Unset = UNSET
    early_payment_discount: bool | Unset = UNSET
    remittance: SendRemittanceInput | Unset = UNSET
    confirm_replaced: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        method: str = self.method

        payment_date = self.payment_date

        reference = self.reference

        amount = self.amount

        currency = self.currency

        rate = self.rate

        rate_date = self.rate_date

        withholdings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.withholdings, Unset):
            withholdings = []
            for withholdings_item_data in self.withholdings:
                withholdings_item = withholdings_item_data.to_dict()
                withholdings.append(withholdings_item)

        early_payment_discount = self.early_payment_discount

        remittance: dict[str, Any] | Unset = UNSET
        if not isinstance(self.remittance, Unset):
            remittance = self.remittance.to_dict()

        confirm_replaced = self.confirm_replaced

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "method": method,
                "paymentDate": payment_date,
                "reference": reference,
            }
        )
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if rate is not UNSET:
            field_dict["rate"] = rate
        if rate_date is not UNSET:
            field_dict["rateDate"] = rate_date
        if withholdings is not UNSET:
            field_dict["withholdings"] = withholdings
        if early_payment_discount is not UNSET:
            field_dict["earlyPaymentDiscount"] = early_payment_discount
        if remittance is not UNSET:
            field_dict["remittance"] = remittance
        if confirm_replaced is not UNSET:
            field_dict["confirmReplaced"] = confirm_replaced

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.breakdown_entry_input import BreakdownEntryInput
        from ..models.send_remittance_input import SendRemittanceInput

        d = dict(src_dict)
        method = check_record_payment_input_method(d.pop("method"))

        payment_date = d.pop("paymentDate")

        reference = d.pop("reference")

        amount = d.pop("amount", UNSET)

        currency = d.pop("currency", UNSET)

        rate = d.pop("rate", UNSET)

        rate_date = d.pop("rateDate", UNSET)

        _withholdings = d.pop("withholdings", UNSET)
        withholdings: list[BreakdownEntryInput] | Unset = UNSET
        if _withholdings is not UNSET:
            withholdings = []
            for withholdings_item_data in _withholdings:
                withholdings_item = BreakdownEntryInput.from_dict(
                    withholdings_item_data
                )

                withholdings.append(withholdings_item)

        early_payment_discount = d.pop("earlyPaymentDiscount", UNSET)

        _remittance = d.pop("remittance", UNSET)
        remittance: SendRemittanceInput | Unset
        if isinstance(_remittance, Unset):
            remittance = UNSET
        else:
            remittance = SendRemittanceInput.from_dict(_remittance)

        confirm_replaced = d.pop("confirmReplaced", UNSET)

        record_payment_input = cls(
            method=method,
            payment_date=payment_date,
            reference=reference,
            amount=amount,
            currency=currency,
            rate=rate,
            rate_date=rate_date,
            withholdings=withholdings,
            early_payment_discount=early_payment_discount,
            remittance=remittance,
            confirm_replaced=confirm_replaced,
        )

        record_payment_input.additional_properties = d
        return record_payment_input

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
