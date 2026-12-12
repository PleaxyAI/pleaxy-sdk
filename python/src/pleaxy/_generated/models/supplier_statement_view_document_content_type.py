from typing import Literal, Set, cast

SupplierStatementViewDocumentContentType = Literal[
    "application/pdf", "image/jpeg", "image/png"
]

SUPPLIER_STATEMENT_VIEW_DOCUMENT_CONTENT_TYPE_VALUES: Set[
    SupplierStatementViewDocumentContentType
] = {
    "application/pdf",
    "image/jpeg",
    "image/png",
}


def check_supplier_statement_view_document_content_type(
    value: str,
) -> SupplierStatementViewDocumentContentType:
    if value in SUPPLIER_STATEMENT_VIEW_DOCUMENT_CONTENT_TYPE_VALUES:
        return cast(SupplierStatementViewDocumentContentType, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUPPLIER_STATEMENT_VIEW_DOCUMENT_CONTENT_TYPE_VALUES!r}"
    )
