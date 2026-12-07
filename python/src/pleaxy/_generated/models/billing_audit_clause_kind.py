from typing import Literal, Set, cast

BillingAuditClauseKind = Literal[
    "credit",
    "discount",
    "early_payment_discount",
    "minimum_commitment",
    "other",
    "payment_terms",
    "price_increase",
    "renewal",
    "termination",
    "tiered_pricing",
]

BILLING_AUDIT_CLAUSE_KIND_VALUES: Set[BillingAuditClauseKind] = {
    "credit",
    "discount",
    "early_payment_discount",
    "minimum_commitment",
    "other",
    "payment_terms",
    "price_increase",
    "renewal",
    "termination",
    "tiered_pricing",
}


def check_billing_audit_clause_kind(value: str) -> BillingAuditClauseKind:
    if value in BILLING_AUDIT_CLAUSE_KIND_VALUES:
        return cast(BillingAuditClauseKind, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BILLING_AUDIT_CLAUSE_KIND_VALUES!r}"
    )
