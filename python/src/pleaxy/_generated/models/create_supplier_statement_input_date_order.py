from typing import Literal, Set, cast

CreateSupplierStatementInputDateOrder = Literal["dmy", "mdy"]

CREATE_SUPPLIER_STATEMENT_INPUT_DATE_ORDER_VALUES: Set[
    CreateSupplierStatementInputDateOrder
] = {
    "dmy",
    "mdy",
}


def check_create_supplier_statement_input_date_order(
    value: str,
) -> CreateSupplierStatementInputDateOrder:
    if value in CREATE_SUPPLIER_STATEMENT_INPUT_DATE_ORDER_VALUES:
        return cast(CreateSupplierStatementInputDateOrder, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_SUPPLIER_STATEMENT_INPUT_DATE_ORDER_VALUES!r}"
    )
