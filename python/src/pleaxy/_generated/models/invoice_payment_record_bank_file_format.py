from typing import Literal, Set, cast

InvoicePaymentRecordBankFileFormat = Literal["nacha", "pain001"]

INVOICE_PAYMENT_RECORD_BANK_FILE_FORMAT_VALUES: Set[
    InvoicePaymentRecordBankFileFormat
] = {
    "nacha",
    "pain001",
}


def check_invoice_payment_record_bank_file_format(
    value: str,
) -> InvoicePaymentRecordBankFileFormat:
    if value in INVOICE_PAYMENT_RECORD_BANK_FILE_FORMAT_VALUES:
        return cast(InvoicePaymentRecordBankFileFormat, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INVOICE_PAYMENT_RECORD_BANK_FILE_FORMAT_VALUES!r}"
    )
