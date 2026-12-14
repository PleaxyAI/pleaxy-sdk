from typing import Literal, Set, cast

ContractResaleInputFormula = Literal["cost_plus", "fixed_rate", "public_less"]

CONTRACT_RESALE_INPUT_FORMULA_VALUES: Set[ContractResaleInputFormula] = {
    "cost_plus",
    "fixed_rate",
    "public_less",
}


def check_contract_resale_input_formula(value: str) -> ContractResaleInputFormula:
    if value in CONTRACT_RESALE_INPUT_FORMULA_VALUES:
        return cast(ContractResaleInputFormula, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_RESALE_INPUT_FORMULA_VALUES!r}"
    )
