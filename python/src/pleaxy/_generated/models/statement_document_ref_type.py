from typing import Literal, Set, cast

StatementDocumentRefType = Literal["credit_note", "invoice", "payment"]

STATEMENT_DOCUMENT_REF_TYPE_VALUES: Set[StatementDocumentRefType] = {
    "credit_note",
    "invoice",
    "payment",
}


def check_statement_document_ref_type(value: str) -> StatementDocumentRefType:
    if value in STATEMENT_DOCUMENT_REF_TYPE_VALUES:
        return cast(StatementDocumentRefType, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {STATEMENT_DOCUMENT_REF_TYPE_VALUES!r}"
    )
