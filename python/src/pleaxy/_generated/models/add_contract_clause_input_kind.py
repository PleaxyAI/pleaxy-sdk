from typing import Literal, Set, cast

AddContractClauseInputKind = Literal[
    "credit",
    "discount",
    "early_payment_discount",
    "minimum_commitment",
    "payment_terms",
    "price_increase",
    "renewal",
    "termination",
    "tiered_pricing",
]

ADD_CONTRACT_CLAUSE_INPUT_KIND_VALUES: Set[AddContractClauseInputKind] = {
    "credit",
    "discount",
    "early_payment_discount",
    "minimum_commitment",
    "payment_terms",
    "price_increase",
    "renewal",
    "termination",
    "tiered_pricing",
}


def check_add_contract_clause_input_kind(value: str) -> AddContractClauseInputKind:
    if value in ADD_CONTRACT_CLAUSE_INPUT_KIND_VALUES:
        return cast(AddContractClauseInputKind, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ADD_CONTRACT_CLAUSE_INPUT_KIND_VALUES!r}"
    )
