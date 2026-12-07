from typing import Literal, Set, cast

BillingAuditFindingFixedDiscountPer = Literal[
    "invoice", "month", "quarter", "term", "year"
]

BILLING_AUDIT_FINDING_FIXED_DISCOUNT_PER_VALUES: Set[
    BillingAuditFindingFixedDiscountPer
] = {
    "invoice",
    "month",
    "quarter",
    "term",
    "year",
}


def check_billing_audit_finding_fixed_discount_per(
    value: str,
) -> BillingAuditFindingFixedDiscountPer:
    if value in BILLING_AUDIT_FINDING_FIXED_DISCOUNT_PER_VALUES:
        return cast(BillingAuditFindingFixedDiscountPer, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BILLING_AUDIT_FINDING_FIXED_DISCOUNT_PER_VALUES!r}"
    )
