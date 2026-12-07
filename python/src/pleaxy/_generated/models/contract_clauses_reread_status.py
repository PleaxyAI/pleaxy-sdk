from typing import Literal, Set, cast

ContractClausesRereadStatus = Literal["done", "failed", "reading"]

CONTRACT_CLAUSES_REREAD_STATUS_VALUES: Set[ContractClausesRereadStatus] = {
    "done",
    "failed",
    "reading",
}


def check_contract_clauses_reread_status(value: str) -> ContractClausesRereadStatus:
    if value in CONTRACT_CLAUSES_REREAD_STATUS_VALUES:
        return cast(ContractClausesRereadStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_CLAUSES_REREAD_STATUS_VALUES!r}"
    )
