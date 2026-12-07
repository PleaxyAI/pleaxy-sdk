from typing import Literal, Set, cast

ContractClausePayByType2From = Literal["next_month_day"]

CONTRACT_CLAUSE_PAY_BY_TYPE_2_FROM_VALUES: Set[ContractClausePayByType2From] = {
    "next_month_day",
}


def check_contract_clause_pay_by_type_2_from(
    value: str,
) -> ContractClausePayByType2From:
    if value in CONTRACT_CLAUSE_PAY_BY_TYPE_2_FROM_VALUES:
        return cast(ContractClausePayByType2From, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_CLAUSE_PAY_BY_TYPE_2_FROM_VALUES!r}"
    )
