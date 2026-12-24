from typing import Literal, cast

ApiKeySummaryScopesItem = Literal["invoices:feed", "orders:fulfill", "payments:record"]

API_KEY_SUMMARY_SCOPES_ITEM_VALUES: set[ApiKeySummaryScopesItem] = {
    "invoices:feed",
    "orders:fulfill",
    "payments:record",
}


def check_api_key_summary_scopes_item(value: str) -> ApiKeySummaryScopesItem:
    if value in API_KEY_SUMMARY_SCOPES_ITEM_VALUES:
        return cast(ApiKeySummaryScopesItem, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {API_KEY_SUMMARY_SCOPES_ITEM_VALUES!r}"
    )
