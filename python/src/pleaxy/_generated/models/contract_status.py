from typing import Literal, Set, cast

ContractStatus = Literal["active", "draft", "expired", "terminated"]

CONTRACT_STATUS_VALUES: Set[ContractStatus] = {
    "active",
    "draft",
    "expired",
    "terminated",
}


def check_contract_status(value: str) -> ContractStatus:
    if value in CONTRACT_STATUS_VALUES:
        return cast(ContractStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_STATUS_VALUES!r}"
    )
