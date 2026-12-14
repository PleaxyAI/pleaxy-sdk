from typing import Literal, Set, cast

RemittanceInstructionsInputAccountType = Literal["checking", "savings"]

REMITTANCE_INSTRUCTIONS_INPUT_ACCOUNT_TYPE_VALUES: Set[
    RemittanceInstructionsInputAccountType
] = {
    "checking",
    "savings",
}


def check_remittance_instructions_input_account_type(
    value: str,
) -> RemittanceInstructionsInputAccountType:
    if value in REMITTANCE_INSTRUCTIONS_INPUT_ACCOUNT_TYPE_VALUES:
        return cast(RemittanceInstructionsInputAccountType, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {REMITTANCE_INSTRUCTIONS_INPUT_ACCOUNT_TYPE_VALUES!r}"
    )
