from typing import Literal, Set, cast

ContractClausePayByType0From = Literal["invoice_date"]

CONTRACT_CLAUSE_PAY_BY_TYPE_0_FROM_VALUES: Set[ContractClausePayByType0From] = {
    "invoice_date",
}


def check_contract_clause_pay_by_type_0_from(
    value: str,
) -> ContractClausePayByType0From:
    if value in CONTRACT_CLAUSE_PAY_BY_TYPE_0_FROM_VALUES:
        return cast(ContractClausePayByType0From, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_CLAUSE_PAY_BY_TYPE_0_FROM_VALUES!r}"
    )
