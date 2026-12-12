from typing import Literal, Set, cast

StatementMessageEmailStatus = Literal["failed", "later", "sent"]

STATEMENT_MESSAGE_EMAIL_STATUS_VALUES: Set[StatementMessageEmailStatus] = {
    "failed",
    "later",
    "sent",
}


def check_statement_message_email_status(value: str) -> StatementMessageEmailStatus:
    if value in STATEMENT_MESSAGE_EMAIL_STATUS_VALUES:
        return cast(StatementMessageEmailStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {STATEMENT_MESSAGE_EMAIL_STATUS_VALUES!r}"
    )
