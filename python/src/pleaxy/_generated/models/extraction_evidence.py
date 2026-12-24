from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.extraction_evidence_confidence import (
    ExtractionEvidenceConfidence,
    check_extraction_evidence_confidence,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ExtractionEvidence")


@_attrs_define
class ExtractionEvidence:
    """
    Attributes:
        page (float | Unset):
        quote (str | Unset):
        confidence (ExtractionEvidenceConfidence | Unset):
    """

    page: float | Unset = UNSET
    quote: str | Unset = UNSET
    confidence: ExtractionEvidenceConfidence | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        page = self.page

        quote = self.quote

        confidence: str | Unset = UNSET
        if not isinstance(self.confidence, Unset):
            confidence = self.confidence

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if page is not UNSET:
            field_dict["page"] = page
        if quote is not UNSET:
            field_dict["quote"] = quote
        if confidence is not UNSET:
            field_dict["confidence"] = confidence

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        page = d.pop("page", UNSET)

        quote = d.pop("quote", UNSET)

        _confidence = d.pop("confidence", UNSET)
        confidence: ExtractionEvidenceConfidence | Unset
        if isinstance(_confidence, Unset):
            confidence = UNSET
        else:
            confidence = check_extraction_evidence_confidence(_confidence)

        extraction_evidence = cls(
            page=page,
            quote=quote,
            confidence=confidence,
        )

        extraction_evidence.additional_properties = d
        return extraction_evidence

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
