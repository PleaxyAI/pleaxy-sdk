from typing import Literal, Set, cast

EditContractClauseInputPer = Literal["invoice", "month", "quarter", "term", "year"]

EDIT_CONTRACT_CLAUSE_INPUT_PER_VALUES: Set[EditContractClauseInputPer] = {
    "invoice",
    "month",
    "quarter",
    "term",
    "year",
}


def check_edit_contract_clause_input_per(value: str) -> EditContractClauseInputPer:
    if value in EDIT_CONTRACT_CLAUSE_INPUT_PER_VALUES:
        return cast(EditContractClauseInputPer, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {EDIT_CONTRACT_CLAUSE_INPUT_PER_VALUES!r}"
    )
