from typing import Literal, Set, cast

RemittanceInstructionsAccountType = Literal["checking", "savings"]

REMITTANCE_INSTRUCTIONS_ACCOUNT_TYPE_VALUES: Set[RemittanceInstructionsAccountType] = {
    "checking",
    "savings",
}


def check_remittance_instructions_account_type(
    value: str,
) -> RemittanceInstructionsAccountType:
    if value in REMITTANCE_INSTRUCTIONS_ACCOUNT_TYPE_VALUES:
        return cast(RemittanceInstructionsAccountType, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {REMITTANCE_INSTRUCTIONS_ACCOUNT_TYPE_VALUES!r}"
    )
