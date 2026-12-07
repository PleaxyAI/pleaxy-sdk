from typing import Literal, Set, cast

ContractClauseTierBasis = Literal["quantity", "spend"]

CONTRACT_CLAUSE_TIER_BASIS_VALUES: Set[ContractClauseTierBasis] = {
    "quantity",
    "spend",
}


def check_contract_clause_tier_basis(value: str) -> ContractClauseTierBasis:
    if value in CONTRACT_CLAUSE_TIER_BASIS_VALUES:
        return cast(ContractClauseTierBasis, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_CLAUSE_TIER_BASIS_VALUES!r}"
    )
