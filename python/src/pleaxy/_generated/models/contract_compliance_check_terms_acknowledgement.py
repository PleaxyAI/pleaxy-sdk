from typing import Literal, Set, cast

ContractComplianceCheckTermsAcknowledgement = Literal[
    "acknowledged", "disputed", "pending"
]

CONTRACT_COMPLIANCE_CHECK_TERMS_ACKNOWLEDGEMENT_VALUES: Set[
    ContractComplianceCheckTermsAcknowledgement
] = {
    "acknowledged",
    "disputed",
    "pending",
}


def check_contract_compliance_check_terms_acknowledgement(
    value: str,
) -> ContractComplianceCheckTermsAcknowledgement:
    if value in CONTRACT_COMPLIANCE_CHECK_TERMS_ACKNOWLEDGEMENT_VALUES:
        return cast(ContractComplianceCheckTermsAcknowledgement, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_COMPLIANCE_CHECK_TERMS_ACKNOWLEDGEMENT_VALUES!r}"
    )
