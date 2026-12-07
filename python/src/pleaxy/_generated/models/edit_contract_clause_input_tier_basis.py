from typing import Literal, Set, cast

EditContractClauseInputTierBasis = Literal["quantity", "spend"]

EDIT_CONTRACT_CLAUSE_INPUT_TIER_BASIS_VALUES: Set[EditContractClauseInputTierBasis] = {
    "quantity",
    "spend",
}


def check_edit_contract_clause_input_tier_basis(
    value: str,
) -> EditContractClauseInputTierBasis:
    if value in EDIT_CONTRACT_CLAUSE_INPUT_TIER_BASIS_VALUES:
        return cast(EditContractClauseInputTierBasis, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {EDIT_CONTRACT_CLAUSE_INPUT_TIER_BASIS_VALUES!r}"
    )
