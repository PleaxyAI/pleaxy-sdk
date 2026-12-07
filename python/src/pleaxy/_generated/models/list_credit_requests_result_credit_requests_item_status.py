from typing import Literal, Set, cast

ListCreditRequestsResultCreditRequestsItemStatus = Literal[
    "closed", "draft", "requested"
]

LIST_CREDIT_REQUESTS_RESULT_CREDIT_REQUESTS_ITEM_STATUS_VALUES: Set[
    ListCreditRequestsResultCreditRequestsItemStatus
] = {
    "closed",
    "draft",
    "requested",
}


def check_list_credit_requests_result_credit_requests_item_status(
    value: str,
) -> ListCreditRequestsResultCreditRequestsItemStatus:
    if value in LIST_CREDIT_REQUESTS_RESULT_CREDIT_REQUESTS_ITEM_STATUS_VALUES:
        return cast(ListCreditRequestsResultCreditRequestsItemStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_CREDIT_REQUESTS_RESULT_CREDIT_REQUESTS_ITEM_STATUS_VALUES!r}"
    )
