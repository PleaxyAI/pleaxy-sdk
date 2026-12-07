from typing import Literal, Set, cast

AddContractClauseInputIndex = Literal["eu_hicp", "uk_cpi", "us_cpi_u"]

ADD_CONTRACT_CLAUSE_INPUT_INDEX_VALUES: Set[AddContractClauseInputIndex] = {
    "eu_hicp",
    "uk_cpi",
    "us_cpi_u",
}


def check_add_contract_clause_input_index(value: str) -> AddContractClauseInputIndex:
    if value in ADD_CONTRACT_CLAUSE_INPUT_INDEX_VALUES:
        return cast(AddContractClauseInputIndex, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ADD_CONTRACT_CLAUSE_INPUT_INDEX_VALUES!r}"
    )
