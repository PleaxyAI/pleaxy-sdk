from typing import Literal, Set, cast

ContractVersionPriceIncreaseUncheckedIndex = Literal["eu_hicp", "uk_cpi", "us_cpi_u"]

CONTRACT_VERSION_PRICE_INCREASE_UNCHECKED_INDEX_VALUES: Set[
    ContractVersionPriceIncreaseUncheckedIndex
] = {
    "eu_hicp",
    "uk_cpi",
    "us_cpi_u",
}


def check_contract_version_price_increase_unchecked_index(
    value: str,
) -> ContractVersionPriceIncreaseUncheckedIndex:
    if value in CONTRACT_VERSION_PRICE_INCREASE_UNCHECKED_INDEX_VALUES:
        return cast(ContractVersionPriceIncreaseUncheckedIndex, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_VERSION_PRICE_INCREASE_UNCHECKED_INDEX_VALUES!r}"
    )
