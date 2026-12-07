from typing import Literal, Set, cast

ContractComplianceCheckStatus = Literal["compliant", "unchecked", "violation"]

CONTRACT_COMPLIANCE_CHECK_STATUS_VALUES: Set[ContractComplianceCheckStatus] = {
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
