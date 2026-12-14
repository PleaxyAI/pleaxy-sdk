from typing import Literal, Set, cast

SupplierRiskExpiringDocumentsState = Literal["attention", "blocked", "none", "ok"]

SUPPLIER_RISK_EXPIRING_DOCUMENTS_STATE_VALUES: Set[
    SupplierRiskExpiringDocumentsState
] = {
    "attention",
    "blocked",
    "none",
    "ok",
}


def check_supplier_risk_expiring_documents_state(
    value: str,
) -> SupplierRiskExpiringDocumentsState:
    if value in SUPPLIER_RISK_EXPIRING_DOCUMENTS_STATE_VALUES:
        return cast(SupplierRiskExpiringDocumentsState, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUPPLIER_RISK_EXPIRING_DOCUMENTS_STATE_VALUES!r}"
    )
