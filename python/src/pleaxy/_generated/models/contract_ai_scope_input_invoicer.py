from typing import Literal, Set, cast

ContractAiScopeInputInvoicer = Literal[
    "anthropic",
    "aws",
    "azure",
    "cohere",
    "coreweave",
    "crusoe",
    "cursor",
    "databricks",
    "gcp",
    "github",
    "lambda",
    "microsoft",
    "mistral",
    "nebius",
    "oci",
    "openai",
    "openrouter",
    "slack",
    "snowflake",
    "xai",
    "zoom",
]

CONTRACT_AI_SCOPE_INPUT_INVOICER_VALUES: Set[ContractAiScopeInputInvoicer] = {
    "anthropic",
    "aws",
    "azure",
    "cohere",
    "coreweave",
    "crusoe",
    "cursor",
    "databricks",
    "gcp",
    "github",
    "lambda",
    "microsoft",
    "mistral",
    "nebius",
    "oci",
    "openai",
    "openrouter",
    "slack",
    "snowflake",
    "xai",
    "zoom",
}


def check_contract_ai_scope_input_invoicer(value: str) -> ContractAiScopeInputInvoicer:
    if value in CONTRACT_AI_SCOPE_INPUT_INVOICER_VALUES:
        return cast(ContractAiScopeInputInvoicer, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_AI_SCOPE_INPUT_INVOICER_VALUES!r}"
    )
