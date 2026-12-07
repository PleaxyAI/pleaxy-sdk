from typing import Literal, Set, cast

ContractClausePer = Literal["invoice", "month", "quarter", "term", "year"]

CONTRACT_CLAUSE_PER_VALUES: Set[ContractClausePer] = {
    "invoice",
    "month",
    "quarter",
    "term",
    "year",
}


def check_contract_clause_per(value: str) -> ContractClausePer:
    if value in CONTRACT_CLAUSE_PER_VALUES:
        return cast(ContractClausePer, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_CLAUSE_PER_VALUES!r}"
    )
