from typing import Literal, Set, cast

ContractClauseIndex = Literal["eu_hicp", "uk_cpi", "us_cpi_u"]

CONTRACT_CLAUSE_INDEX_VALUES: Set[ContractClauseIndex] = {
    "eu_hicp",
    "uk_cpi",
    "us_cpi_u",
}


def check_contract_clause_index(value: str) -> ContractClauseIndex:
    if value in CONTRACT_CLAUSE_INDEX_VALUES:
        return cast(ContractClauseIndex, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_CLAUSE_INDEX_VALUES!r}"
    )
