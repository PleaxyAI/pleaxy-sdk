from typing import Literal, Set, cast

CreateContractInputStatus = Literal["active", "draft", "expired", "terminated"]

CREATE_CONTRACT_INPUT_STATUS_VALUES: Set[CreateContractInputStatus] = {
    "active",
    "draft",
    "expired",
    "terminated",
}


def check_create_contract_input_status(value: str) -> CreateContractInputStatus:
    if value in CREATE_CONTRACT_INPUT_STATUS_VALUES:
        return cast(CreateContractInputStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREATE_CONTRACT_INPUT_STATUS_VALUES!r}"
    )
