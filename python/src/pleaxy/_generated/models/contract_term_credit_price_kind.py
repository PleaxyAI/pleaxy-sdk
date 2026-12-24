from typing import Literal, cast

ContractTermCreditPriceKind = Literal["capacity", "commit", "on_demand"]

CONTRACT_TERM_CREDIT_PRICE_KIND_VALUES: set[ContractTermCreditPriceKind] = {
    "capacity",
    "commit",
    "on_demand",
}


def check_contract_term_credit_price_kind(value: str) -> ContractTermCreditPriceKind:
    if value in CONTRACT_TERM_CREDIT_PRICE_KIND_VALUES:
        return cast(ContractTermCreditPriceKind, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_TERM_CREDIT_PRICE_KIND_VALUES!r}"
    )
