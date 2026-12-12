from typing import Literal, Set, cast

StatementReachBlockedBy = Literal["email_off", "no_channel"]

STATEMENT_REACH_BLOCKED_BY_VALUES: Set[StatementReachBlockedBy] = {
    "email_off",
    "no_channel",
}


def check_statement_reach_blocked_by(value: str) -> StatementReachBlockedBy:
    if value in STATEMENT_REACH_BLOCKED_BY_VALUES:
        return cast(StatementReachBlockedBy, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {STATEMENT_REACH_BLOCKED_BY_VALUES!r}"
    )
