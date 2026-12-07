from typing import Literal, Set, cast

ContractSupplierViewClausesRereadStatus = Literal["done", "failed", "reading"]

CONTRACT_SUPPLIER_VIEW_CLAUSES_REREAD_STATUS_VALUES: Set[
    ContractSupplierViewClausesRereadStatus
] = {
    "done",
    "failed",
    "reading",
}


def check_contract_supplier_view_clauses_reread_status(
    value: str,
) -> ContractSupplierViewClausesRereadStatus:
    if value in CONTRACT_SUPPLIER_VIEW_CLAUSES_REREAD_STATUS_VALUES:
        return cast(ContractSupplierViewClausesRereadStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_SUPPLIER_VIEW_CLAUSES_REREAD_STATUS_VALUES!r}"
    )
