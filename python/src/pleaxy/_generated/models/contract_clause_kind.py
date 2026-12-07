from typing import Literal, Set, cast

ContractClauseKind = Literal[
    "credit",
    "discount",
    "early_payment_discount",
    "minimum_commitment",
    "other",
    "payment_terms",
    "price_increase",
    "renewal",
    "termination",
    "tiered_pricing",
]

CONTRACT_CLAUSE_KIND_VALUES: Set[ContractClauseKind] = {
    "credit",
    "discount",
    "early_payment_discount",
    "minimum_commitment",
    "other",
    "payment_terms",
    "price_increase",
    "renewal",
    "termination",
    "tiered_pricing",
}


def check_contract_clause_kind(value: str) -> ContractClauseKind:
    if value in CONTRACT_CLAUSE_KIND_VALUES:
        return cast(ContractClauseKind, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_CLAUSE_KIND_VALUES!r}"
    )
