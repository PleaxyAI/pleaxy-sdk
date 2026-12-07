from typing import Literal, Set, cast

AddContractClauseInputPer = Literal["invoice", "month", "quarter", "term", "year"]

ADD_CONTRACT_CLAUSE_INPUT_PER_VALUES: Set[AddContractClauseInputPer] = {
    "invoice",
    "month",
    "quarter",
    "term",
    "year",
}


def check_add_contract_clause_input_per(value: str) -> AddContractClauseInputPer:
    if value in ADD_CONTRACT_CLAUSE_INPUT_PER_VALUES:
        return cast(AddContractClauseInputPer, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ADD_CONTRACT_CLAUSE_INPUT_PER_VALUES!r}"
    )
