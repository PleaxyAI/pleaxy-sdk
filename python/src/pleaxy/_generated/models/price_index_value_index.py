from typing import Literal, Set, cast

PriceIndexValueIndex = Literal["eu_hicp", "uk_cpi", "us_cpi_u"]

PRICE_INDEX_VALUE_INDEX_VALUES: Set[PriceIndexValueIndex] = {
    "eu_hicp",
    "uk_cpi",
    "us_cpi_u",
}


def check_price_index_value_index(value: str) -> PriceIndexValueIndex:
    if value in PRICE_INDEX_VALUE_INDEX_VALUES:
        return cast(PriceIndexValueIndex, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PRICE_INDEX_VALUE_INDEX_VALUES!r}"
    )
