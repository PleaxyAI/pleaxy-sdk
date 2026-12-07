from typing import Literal, Set, cast

PriceIncreaseFindingIndex = Literal["eu_hicp", "uk_cpi", "us_cpi_u"]

PRICE_INCREASE_FINDING_INDEX_VALUES: Set[PriceIncreaseFindingIndex] = {
    "eu_hicp",
    "uk_cpi",
    "us_cpi_u",
}


def check_price_increase_finding_index(value: str) -> PriceIncreaseFindingIndex:
    if value in PRICE_INCREASE_FINDING_INDEX_VALUES:
        return cast(PriceIncreaseFindingIndex, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PRICE_INCREASE_FINDING_INDEX_VALUES!r}"
    )
