from typing import Literal, Set, cast

ContractVersionAcknowledgementStatus = Literal["acknowledged", "disputed", "pending"]

CONTRACT_VERSION_ACKNOWLEDGEMENT_STATUS_VALUES: Set[
    ContractVersionAcknowledgementStatus
] = {
    "acknowledged",
    "disputed",
    "pending",
}


def check_contract_version_acknowledgement_status(
    value: str,
) -> ContractVersionAcknowledgementStatus:
    if value in CONTRACT_VERSION_ACKNOWLEDGEMENT_STATUS_VALUES:
        return cast(ContractVersionAcknowledgementStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_VERSION_ACKNOWLEDGEMENT_STATUS_VALUES!r}"
    )
