from typing import Literal, cast

InvoicePaymentRecordMethod = Literal[
    "ach", "card", "check", "credit", "nothing_due", "other", "wire"
]

INVOICE_PAYMENT_RECORD_METHOD_VALUES: set[InvoicePaymentRecordMethod] = {
    "ach",
    "card",
    "check",
    "credit",
    "nothing_due",
    "other",
    "wire",
}


def check_invoice_payment_record_method(value: str) -> InvoicePaymentRecordMethod:
    if value in INVOICE_PAYMENT_RECORD_METHOD_VALUES:
        return cast(InvoicePaymentRecordMethod, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INVOICE_PAYMENT_RECORD_METHOD_VALUES!r}"
    )
