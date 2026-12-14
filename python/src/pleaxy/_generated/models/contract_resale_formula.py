from typing import Literal, Set, cast

ContractResaleFormula = Literal["cost_plus", "fixed_rate", "public_less"]

CONTRACT_RESALE_FORMULA_VALUES: Set[ContractResaleFormula] = {
    "cost_plus",
    "fixed_rate",
    "public_less",
}


def check_contract_resale_formula(value: str) -> ContractResaleFormula:
    if value in CONTRACT_RESALE_FORMULA_VALUES:
        return cast(ContractResaleFormula, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_RESALE_FORMULA_VALUES!r}"
    )
