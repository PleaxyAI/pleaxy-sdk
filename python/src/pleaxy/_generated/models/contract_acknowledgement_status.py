from typing import Literal, Set, cast

ContractAcknowledgementStatus = Literal["acknowledged", "disputed", "pending"]

CONTRACT_ACKNOWLEDGEMENT_STATUS_VALUES: Set[ContractAcknowledgementStatus] = {
    "acknowledged",
    "disputed",
    "pending",
}


def check_contract_acknowledgement_status(value: str) -> ContractAcknowledgementStatus:
    if value in CONTRACT_ACKNOWLEDGEMENT_STATUS_VALUES:
        return cast(ContractAcknowledgementStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_ACKNOWLEDGEMENT_STATUS_VALUES!r}"
    )
