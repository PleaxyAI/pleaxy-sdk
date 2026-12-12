from typing import Literal, Set, cast

SupplierStatementSummaryDocumentContentType = Literal[
    "application/pdf", "image/jpeg", "image/png"
]

SUPPLIER_STATEMENT_SUMMARY_DOCUMENT_CONTENT_TYPE_VALUES: Set[
    SupplierStatementSummaryDocumentContentType
] = {
    "application/pdf",
    "image/jpeg",
    "image/png",
}


def check_supplier_statement_summary_document_content_type(
    value: str,
) -> SupplierStatementSummaryDocumentContentType:
    if value in SUPPLIER_STATEMENT_SUMMARY_DOCUMENT_CONTENT_TYPE_VALUES:
        return cast(SupplierStatementSummaryDocumentContentType, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUPPLIER_STATEMENT_SUMMARY_DOCUMENT_CONTENT_TYPE_VALUES!r}"
    )
