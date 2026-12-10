from typing import Literal, Set, cast

ReceiptReadingDocumentType = Literal[
    "delivery_note", "invoice", "other", "packing_slip", "service_report", "timesheet"
]

RECEIPT_READING_DOCUMENT_TYPE_VALUES: Set[ReceiptReadingDocumentType] = {
    "delivery_note",
    "invoice",
    "other",
    "packing_slip",
    "service_report",
    "timesheet",
}


def check_receipt_reading_document_type(value: str) -> ReceiptReadingDocumentType:
    if value in RECEIPT_READING_DOCUMENT_TYPE_VALUES:
        return cast(ReceiptReadingDocumentType, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RECEIPT_READING_DOCUMENT_TYPE_VALUES!r}"
    )
