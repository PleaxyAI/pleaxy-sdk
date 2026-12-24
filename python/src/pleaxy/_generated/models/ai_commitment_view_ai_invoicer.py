from typing import Literal, cast

AiCommitmentViewAiInvoicer = Literal[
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

AI_COMMITMENT_VIEW_AI_INVOICER_VALUES: set[AiCommitmentViewAiInvoicer] = {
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


def check_ai_commitment_view_ai_invoicer(value: str) -> AiCommitmentViewAiInvoicer:
    if value in AI_COMMITMENT_VIEW_AI_INVOICER_VALUES:
        return cast(AiCommitmentViewAiInvoicer, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {AI_COMMITMENT_VIEW_AI_INVOICER_VALUES!r}"
    )
