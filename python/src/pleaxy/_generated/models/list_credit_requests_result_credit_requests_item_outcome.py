from typing import Literal, Set, cast

ListCreditRequestsResultCreditRequestsItemOutcome = Literal[
    "credited", "declined", "partly_credited", "withdrawn"
]

LIST_CREDIT_REQUESTS_RESULT_CREDIT_REQUESTS_ITEM_OUTCOME_VALUES: Set[
    ListCreditRequestsResultCreditRequestsItemOutcome
] = {
    "credited",
    "declined",
    "partly_credited",
    "withdrawn",
}


def check_list_credit_requests_result_credit_requests_item_outcome(
    value: str,
) -> ListCreditRequestsResultCreditRequestsItemOutcome:
    if value in LIST_CREDIT_REQUESTS_RESULT_CREDIT_REQUESTS_ITEM_OUTCOME_VALUES:
        return cast(ListCreditRequestsResultCreditRequestsItemOutcome, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_CREDIT_REQUESTS_RESULT_CREDIT_REQUESTS_ITEM_OUTCOME_VALUES!r}"
    )
