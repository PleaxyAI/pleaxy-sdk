from typing import Literal, Set, cast

ContractSupplierViewPaymentTermsRuleType1From = Literal["next_month_day"]

CONTRACT_SUPPLIER_VIEW_PAYMENT_TERMS_RULE_TYPE_1_FROM_VALUES: Set[
    ContractSupplierViewPaymentTermsRuleType1From
] = {
    "next_month_day",
}


def check_contract_supplier_view_payment_terms_rule_type_1_from(
    value: str,
) -> ContractSupplierViewPaymentTermsRuleType1From:
    if value in CONTRACT_SUPPLIER_VIEW_PAYMENT_TERMS_RULE_TYPE_1_FROM_VALUES:
        return cast(ContractSupplierViewPaymentTermsRuleType1From, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_SUPPLIER_VIEW_PAYMENT_TERMS_RULE_TYPE_1_FROM_VALUES!r}"
    )
