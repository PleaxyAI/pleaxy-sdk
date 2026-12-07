from typing import Literal, Set, cast

ListPriceIndexesResultIndexesItemIndex = Literal["eu_hicp", "uk_cpi", "us_cpi_u"]

LIST_PRICE_INDEXES_RESULT_INDEXES_ITEM_INDEX_VALUES: Set[
    ListPriceIndexesResultIndexesItemIndex
] = {
    "eu_hicp",
    "uk_cpi",
    "us_cpi_u",
}


def check_list_price_indexes_result_indexes_item_index(
    value: str,
) -> ListPriceIndexesResultIndexesItemIndex:
    if value in LIST_PRICE_INDEXES_RESULT_INDEXES_ITEM_INDEX_VALUES:
        return cast(ListPriceIndexesResultIndexesItemIndex, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_PRICE_INDEXES_RESULT_INDEXES_ITEM_INDEX_VALUES!r}"
    )
