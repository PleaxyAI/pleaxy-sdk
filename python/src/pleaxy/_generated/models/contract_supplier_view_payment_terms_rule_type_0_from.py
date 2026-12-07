from typing import Literal, Set, cast

ContractSupplierViewPaymentTermsRuleType0From = Literal["end_of_month"]

CONTRACT_SUPPLIER_VIEW_PAYMENT_TERMS_RULE_TYPE_0_FROM_VALUES: Set[
    ContractSupplierViewPaymentTermsRuleType0From
] = {
    "end_of_month",
}


def check_contract_supplier_view_payment_terms_rule_type_0_from(
    value: str,
) -> ContractSupplierViewPaymentTermsRuleType0From:
    if value in CONTRACT_SUPPLIER_VIEW_PAYMENT_TERMS_RULE_TYPE_0_FROM_VALUES:
        return cast(ContractSupplierViewPaymentTermsRuleType0From, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_SUPPLIER_VIEW_PAYMENT_TERMS_RULE_TYPE_0_FROM_VALUES!r}"
    )
