from typing import Literal, Set, cast

BillingAuditFindingKind = Literal["recover", "review"]

BILLING_AUDIT_FINDING_KIND_VALUES: Set[BillingAuditFindingKind] = {
    "recover",
    "review",
}


def check_billing_audit_finding_kind(value: str) -> BillingAuditFindingKind:
    if value in BILLING_AUDIT_FINDING_KIND_VALUES:
        return cast(BillingAuditFindingKind, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BILLING_AUDIT_FINDING_KIND_VALUES!r}"
    )
