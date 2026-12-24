from typing import Literal, cast

ListCreditRequestsResultCreditRequestsItemSource = Literal["audit", "invoice"]

LIST_CREDIT_REQUESTS_RESULT_CREDIT_REQUESTS_ITEM_SOURCE_VALUES: set[
    ListCreditRequestsResultCreditRequestsItemSource
] = {
    "audit",
    "invoice",
}


def check_list_credit_requests_result_credit_requests_item_source(
    value: str,
) -> ListCreditRequestsResultCreditRequestsItemSource:
    if value in LIST_CREDIT_REQUESTS_RESULT_CREDIT_REQUESTS_ITEM_SOURCE_VALUES:
        return cast(ListCreditRequestsResultCreditRequestsItemSource, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_CREDIT_REQUESTS_RESULT_CREDIT_REQUESTS_ITEM_SOURCE_VALUES!r}"
    )
