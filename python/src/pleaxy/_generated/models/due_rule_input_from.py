from typing import Literal, Set, cast

DueRuleInputFrom = Literal["end_of_month", "invoice_date", "next_month_day"]

DUE_RULE_INPUT_FROM_VALUES: Set[DueRuleInputFrom] = {
    "end_of_month",
    "invoice_date",
    "next_month_day",
}


def check_due_rule_input_from(value: str) -> DueRuleInputFrom:
    if value in DUE_RULE_INPUT_FROM_VALUES:
        return cast(DueRuleInputFrom, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {DUE_RULE_INPUT_FROM_VALUES!r}"
    )
