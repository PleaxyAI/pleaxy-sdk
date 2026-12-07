from typing import Literal, Set, cast

ContractTermAiInvoicer = Literal[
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

CONTRACT_TERM_AI_INVOICER_VALUES: Set[ContractTermAiInvoicer] = {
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


def check_contract_term_ai_invoicer(value: str) -> ContractTermAiInvoicer:
    if value in CONTRACT_TERM_AI_INVOICER_VALUES:
        return cast(ContractTermAiInvoicer, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_TERM_AI_INVOICER_VALUES!r}"
    )
