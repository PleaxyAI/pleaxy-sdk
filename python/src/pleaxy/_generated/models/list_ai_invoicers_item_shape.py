from typing import Literal, cast

ListAiInvoicersItemShape = Literal["capacity", "credits", "seats", "tokens", "usage"]

LIST_AI_INVOICERS_ITEM_SHAPE_VALUES: set[ListAiInvoicersItemShape] = {
    "capacity",
    "credits",
    "seats",
    "tokens",
    "usage",
}


def check_list_ai_invoicers_item_shape(value: str) -> ListAiInvoicersItemShape:
    if value in LIST_AI_INVOICERS_ITEM_SHAPE_VALUES:
        return cast(ListAiInvoicersItemShape, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_AI_INVOICERS_ITEM_SHAPE_VALUES!r}"
    )
