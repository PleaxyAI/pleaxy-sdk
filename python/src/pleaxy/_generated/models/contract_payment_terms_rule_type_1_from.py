from typing import Literal, Set, cast

ContractPaymentTermsRuleType1From = Literal["next_month_day"]

CONTRACT_PAYMENT_TERMS_RULE_TYPE_1_FROM_VALUES: Set[
    ContractPaymentTermsRuleType1From
] = {
    "next_month_day",
}


def check_contract_payment_terms_rule_type_1_from(
    value: str,
) -> ContractPaymentTermsRuleType1From:
    if value in CONTRACT_PAYMENT_TERMS_RULE_TYPE_1_FROM_VALUES:
        return cast(ContractPaymentTermsRuleType1From, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_PAYMENT_TERMS_RULE_TYPE_1_FROM_VALUES!r}"
    )
