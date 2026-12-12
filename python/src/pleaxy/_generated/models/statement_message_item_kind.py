from typing import Literal, Set, cast

StatementMessageItemKind = Literal["credit", "invoice"]

STATEMENT_MESSAGE_ITEM_KIND_VALUES: Set[StatementMessageItemKind] = {
    "credit",
    "invoice",
}


def check_statement_message_item_kind(value: str) -> StatementMessageItemKind:
    if value in STATEMENT_MESSAGE_ITEM_KIND_VALUES:
        return cast(StatementMessageItemKind, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {STATEMENT_MESSAGE_ITEM_KIND_VALUES!r}"
    )
