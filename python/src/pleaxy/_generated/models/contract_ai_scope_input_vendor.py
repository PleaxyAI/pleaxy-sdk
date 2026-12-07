from typing import Literal, Set, cast

ContractAiScopeInputVendor = Literal[
    "amazon",
    "anthropic",
    "cohere",
    "databricks",
    "deepseek",
    "google",
    "meta",
    "microsoft",
    "mistral",
    "nvidia",
    "openai",
    "snowflake",
    "unknown",
    "xai",
]

CONTRACT_AI_SCOPE_INPUT_VENDOR_VALUES: Set[ContractAiScopeInputVendor] = {
    "amazon",
    "anthropic",
    "cohere",
    "databricks",
    "deepseek",
    "google",
    "meta",
    "microsoft",
    "mistral",
    "nvidia",
    "openai",
    "snowflake",
    "unknown",
    "xai",
}


def check_contract_ai_scope_input_vendor(value: str) -> ContractAiScopeInputVendor:
    if value in CONTRACT_AI_SCOPE_INPUT_VENDOR_VALUES:
        return cast(ContractAiScopeInputVendor, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_AI_SCOPE_INPUT_VENDOR_VALUES!r}"
    )
