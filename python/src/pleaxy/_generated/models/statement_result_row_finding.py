from typing import Literal, Set, cast

StatementResultRowFinding = Literal[
    "amount_differs",
    "credit_amount_differs",
    "credit_matched",
    "credit_missing",
    "credit_not_on_statement",
    "currency_differs",
    "duplicate_line",
    "matched",
    "missing",
    "not_on_statement",
    "not_payable",
    "number_differs",
    "paid_here",
    "paid_since",
    "payment_matched",
    "payment_not_on_statement",
    "payment_unknown",
]

STATEMENT_RESULT_ROW_FINDING_VALUES: Set[StatementResultRowFinding] = {
    "amount_differs",
    "credit_amount_differs",
    "credit_matched",
    "credit_missing",
    "credit_not_on_statement",
    "currency_differs",
    "duplicate_line",
    "matched",
    "missing",
    "not_on_statement",
    "not_payable",
    "number_differs",
    "paid_here",
    "paid_since",
    "payment_matched",
    "payment_not_on_statement",
    "payment_unknown",
}


def check_statement_result_row_finding(value: str) -> StatementResultRowFinding:
    if value in STATEMENT_RESULT_ROW_FINDING_VALUES:
        return cast(StatementResultRowFinding, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {STATEMENT_RESULT_ROW_FINDING_VALUES!r}"
    )
