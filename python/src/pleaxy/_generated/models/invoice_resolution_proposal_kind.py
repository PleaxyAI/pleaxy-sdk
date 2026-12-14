from typing import Literal, Set, cast

InvoiceResolutionProposalKind = Literal[
    "corrected_invoice", "credit_note", "explanation"
]

INVOICE_RESOLUTION_PROPOSAL_KIND_VALUES: Set[InvoiceResolutionProposalKind] = {
    "corrected_invoice",
    "credit_note",
    "explanation",
}


def check_invoice_resolution_proposal_kind(value: str) -> InvoiceResolutionProposalKind:
    if value in INVOICE_RESOLUTION_PROPOSAL_KIND_VALUES:
        return cast(InvoiceResolutionProposalKind, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {INVOICE_RESOLUTION_PROPOSAL_KIND_VALUES!r}"
    )
