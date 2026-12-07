from typing import Literal, Set, cast

ContractComplianceResultStatus = Literal["compliant", "unchecked", "violation"]

CONTRACT_COMPLIANCE_RESULT_STATUS_VALUES: Set[ContractComplianceResultStatus] = {
    "compliant",
    "unchecked",
    "violation",
}


def check_contract_compliance_result_status(
    value: str,
) -> ContractComplianceResultStatus:
    if value in CONTRACT_COMPLIANCE_RESULT_STATUS_VALUES:
        return cast(ContractComplianceResultStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_COMPLIANCE_RESULT_STATUS_VALUES!r}"
    )
