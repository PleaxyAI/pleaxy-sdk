from typing import Literal, Set, cast

ContractTermAiMeter = Literal[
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

CONTRACT_TERM_AI_METER_VALUES: Set[ContractTermAiMeter] = {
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


def check_contract_term_ai_meter(value: str) -> ContractTermAiMeter:
    if value in CONTRACT_TERM_AI_METER_VALUES:
        return cast(ContractTermAiMeter, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_TERM_AI_METER_VALUES!r}"
    )
