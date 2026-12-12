from typing import Literal, Set, cast

StatementLineKind = Literal["credit", "invoice", "payment"]

STATEMENT_LINE_KIND_VALUES: Set[StatementLineKind] = {
    "credit",
    "invoice",
    "payment",
}


def check_statement_line_kind(value: str) -> StatementLineKind:
    if value in STATEMENT_LINE_KIND_VALUES:
        return cast(StatementLineKind, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {STATEMENT_LINE_KIND_VALUES!r}"
    )
