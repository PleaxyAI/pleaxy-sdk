from typing import Literal, Set, cast

ContractVersionStatus = Literal["active", "draft", "expired", "terminated"]

CONTRACT_VERSION_STATUS_VALUES: Set[ContractVersionStatus] = {
    "active",
    "draft",
    "expired",
    "terminated",
}


def check_contract_version_status(value: str) -> ContractVersionStatus:
    if value in CONTRACT_VERSION_STATUS_VALUES:
        return cast(ContractVersionStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_VERSION_STATUS_VALUES!r}"
    )
