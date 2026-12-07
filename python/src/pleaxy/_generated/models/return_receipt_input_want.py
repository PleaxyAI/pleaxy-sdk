from typing import Literal, Set, cast

ReturnReceiptInputWant = Literal["credit_note", "none", "replacement"]

RETURN_RECEIPT_INPUT_WANT_VALUES: Set[ReturnReceiptInputWant] = {
    "credit_note",
    "none",
    "replacement",
}


def check_return_receipt_input_want(value: str) -> ReturnReceiptInputWant:
    if value in RETURN_RECEIPT_INPUT_WANT_VALUES:
        return cast(ReturnReceiptInputWant, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RETURN_RECEIPT_INPUT_WANT_VALUES!r}"
    )
