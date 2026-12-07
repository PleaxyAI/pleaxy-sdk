from typing import Literal, Set, cast

ContractComplianceResultTermsAcknowledgement = Literal[
    "acknowledged", "disputed", "pending"
]

CONTRACT_COMPLIANCE_RESULT_TERMS_ACKNOWLEDGEMENT_VALUES: Set[
    ContractComplianceResultTermsAcknowledgement
] = {
    "acknowledged",
    "disputed",
    "pending",
}


def check_contract_compliance_result_terms_acknowledgement(
    value: str,
) -> ContractComplianceResultTermsAcknowledgement:
    if value in CONTRACT_COMPLIANCE_RESULT_TERMS_ACKNOWLEDGEMENT_VALUES:
        return cast(ContractComplianceResultTermsAcknowledgement, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_COMPLIANCE_RESULT_TERMS_ACKNOWLEDGEMENT_VALUES!r}"
    )
