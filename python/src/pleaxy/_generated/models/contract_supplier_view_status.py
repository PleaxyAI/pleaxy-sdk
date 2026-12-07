from typing import Literal, Set, cast

ContractSupplierViewStatus = Literal["active", "draft", "expired", "terminated"]

CONTRACT_SUPPLIER_VIEW_STATUS_VALUES: Set[ContractSupplierViewStatus] = {
    "active",
    "draft",
    "expired",
    "terminated",
}


def check_contract_supplier_view_status(value: str) -> ContractSupplierViewStatus:
    if value in CONTRACT_SUPPLIER_VIEW_STATUS_VALUES:
        return cast(ContractSupplierViewStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_SUPPLIER_VIEW_STATUS_VALUES!r}"
    )
