from typing import Literal, cast

ContractComplianceCheckStatus = Literal["compliant", "unchecked", "violation"]

CONTRACT_COMPLIANCE_CHECK_STATUS_VALUES: set[ContractComplianceCheckStatus] = {
    "compliant",
    "unchecked",
    "violation",
}


def check_contract_compliance_check_status(value: str) -> ContractComplianceCheckStatus:
    if value in CONTRACT_COMPLIANCE_CHECK_STATUS_VALUES:
        return cast(ContractComplianceCheckStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_COMPLIANCE_CHECK_STATUS_VALUES!r}"
    )
