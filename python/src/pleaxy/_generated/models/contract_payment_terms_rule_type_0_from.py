from typing import Literal, Set, cast

ContractPaymentTermsRuleType0From = Literal["end_of_month"]

CONTRACT_PAYMENT_TERMS_RULE_TYPE_0_FROM_VALUES: Set[
    ContractPaymentTermsRuleType0From
] = {
    "end_of_month",
}


def check_contract_payment_terms_rule_type_0_from(
    value: str,
) -> ContractPaymentTermsRuleType0From:
    if value in CONTRACT_PAYMENT_TERMS_RULE_TYPE_0_FROM_VALUES:
        return cast(ContractPaymentTermsRuleType0From, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_PAYMENT_TERMS_RULE_TYPE_0_FROM_VALUES!r}"
    )
