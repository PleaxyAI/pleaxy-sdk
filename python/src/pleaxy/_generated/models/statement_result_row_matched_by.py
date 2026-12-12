from typing import Literal, Set, cast

StatementResultRowMatchedBy = Literal["amount_date", "digits", "number", "reference"]

STATEMENT_RESULT_ROW_MATCHED_BY_VALUES: Set[StatementResultRowMatchedBy] = {
    "amount_date",
    "digits",
    "number",
    "reference",
}


def check_statement_result_row_matched_by(value: str) -> StatementResultRowMatchedBy:
    if value in STATEMENT_RESULT_ROW_MATCHED_BY_VALUES:
        return cast(StatementResultRowMatchedBy, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {STATEMENT_RESULT_ROW_MATCHED_BY_VALUES!r}"
    )
