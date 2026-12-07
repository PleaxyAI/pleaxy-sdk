from typing import Literal, Set, cast

AddContractClauseInputTierBasis = Literal["quantity", "spend"]

ADD_CONTRACT_CLAUSE_INPUT_TIER_BASIS_VALUES: Set[AddContractClauseInputTierBasis] = {
    "quantity",
    "spend",
}


def check_add_contract_clause_input_tier_basis(
    value: str,
) -> AddContractClauseInputTierBasis:
    if value in ADD_CONTRACT_CLAUSE_INPUT_TIER_BASIS_VALUES:
        return cast(AddContractClauseInputTierBasis, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {ADD_CONTRACT_CLAUSE_INPUT_TIER_BASIS_VALUES!r}"
    )
