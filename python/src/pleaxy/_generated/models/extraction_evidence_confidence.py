from typing import Literal, Set, cast

ExtractionEvidenceConfidence = Literal["high", "low", "medium"]

EXTRACTION_EVIDENCE_CONFIDENCE_VALUES: Set[ExtractionEvidenceConfidence] = {
    "high",
    "low",
    "medium",
}


def check_extraction_evidence_confidence(value: str) -> ExtractionEvidenceConfidence:
    if value in EXTRACTION_EVIDENCE_CONFIDENCE_VALUES:
        return cast(ExtractionEvidenceConfidence, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {EXTRACTION_EVIDENCE_CONFIDENCE_VALUES!r}"
    )
