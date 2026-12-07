from typing import Literal, Set, cast

ContractClausePayByType1From = Literal["end_of_month"]

CONTRACT_CLAUSE_PAY_BY_TYPE_1_FROM_VALUES: Set[ContractClausePayByType1From] = {
    "end_of_month",
}


def check_contract_clause_pay_by_type_1_from(
    value: str,
) -> ContractClausePayByType1From:
    if value in CONTRACT_CLAUSE_PAY_BY_TYPE_1_FROM_VALUES:
        return cast(ContractClausePayByType1From, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_CLAUSE_PAY_BY_TYPE_1_FROM_VALUES!r}"
    )
