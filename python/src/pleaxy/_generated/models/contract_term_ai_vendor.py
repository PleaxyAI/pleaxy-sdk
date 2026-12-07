from typing import Literal, Set, cast

ContractTermAiVendor = Literal[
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

CONTRACT_TERM_AI_VENDOR_VALUES: Set[ContractTermAiVendor] = {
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


def check_contract_term_ai_vendor(value: str) -> ContractTermAiVendor:
    if value in CONTRACT_TERM_AI_VENDOR_VALUES:
        return cast(ContractTermAiVendor, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_TERM_AI_VENDOR_VALUES!r}"
    )
