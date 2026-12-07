from typing import Literal, Set, cast

ContractAiScopeInputMeter = Literal[
    "audio_seconds",
    "batch_input_tokens",
    "batch_output_tokens",
    "cache_write_tokens",
    "cached_input_tokens",
    "cluster_hours",
    "embeddings_tokens",
    "gpu_hours",
    "images",
    "input_tokens",
    "model_units_hours",
    "other",
    "output_tokens",
    "prepaid_credit",
    "ptu_hours",
    "requests",
    "seats",
]

CONTRACT_AI_SCOPE_INPUT_METER_VALUES: Set[ContractAiScopeInputMeter] = {
    "audio_seconds",
    "batch_input_tokens",
    "batch_output_tokens",
    "cache_write_tokens",
    "cached_input_tokens",
    "cluster_hours",
    "embeddings_tokens",
    "gpu_hours",
    "images",
    "input_tokens",
    "model_units_hours",
    "other",
    "output_tokens",
    "prepaid_credit",
    "ptu_hours",
    "requests",
    "seats",
}


def check_contract_ai_scope_input_meter(value: str) -> ContractAiScopeInputMeter:
    if value in CONTRACT_AI_SCOPE_INPUT_METER_VALUES:
        return cast(ContractAiScopeInputMeter, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_AI_SCOPE_INPUT_METER_VALUES!r}"
    )
