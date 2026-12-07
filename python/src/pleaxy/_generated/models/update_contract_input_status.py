from typing import Literal, Set, cast

UpdateContractInputStatus = Literal["active", "draft", "expired", "terminated"]

UPDATE_CONTRACT_INPUT_STATUS_VALUES: Set[UpdateContractInputStatus] = {
    "active",
    "draft",
    "expired",
    "terminated",
}


def check_update_contract_input_status(value: str) -> UpdateContractInputStatus:
    if value in UPDATE_CONTRACT_INPUT_STATUS_VALUES:
        return cast(UpdateContractInputStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {UPDATE_CONTRACT_INPUT_STATUS_VALUES!r}"
    )
