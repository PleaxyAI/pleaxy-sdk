from typing import Literal, Set, cast

EditContractClauseInputIndex = Literal["eu_hicp", "uk_cpi", "us_cpi_u"]

EDIT_CONTRACT_CLAUSE_INPUT_INDEX_VALUES: Set[EditContractClauseInputIndex] = {
    "eu_hicp",
    "uk_cpi",
    "us_cpi_u",
}


def check_edit_contract_clause_input_index(value: str) -> EditContractClauseInputIndex:
    if value in EDIT_CONTRACT_CLAUSE_INPUT_INDEX_VALUES:
        return cast(EditContractClauseInputIndex, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {EDIT_CONTRACT_CLAUSE_INPUT_INDEX_VALUES!r}"
    )
