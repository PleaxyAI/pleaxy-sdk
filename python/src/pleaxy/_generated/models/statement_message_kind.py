from typing import Literal, Set, cast

StatementMessageKind = Literal["documents_requested", "payment_details_sent"]

STATEMENT_MESSAGE_KIND_VALUES: Set[StatementMessageKind] = {
    "documents_requested",
    "payment_details_sent",
}


def check_statement_message_kind(value: str) -> StatementMessageKind:
    if value in STATEMENT_MESSAGE_KIND_VALUES:
        return cast(StatementMessageKind, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {STATEMENT_MESSAGE_KIND_VALUES!r}"
    )
