from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
        page (Union[Unset, float]):
        quote (Union[Unset, str]):
        confidence (Union[Unset, ExtractionEvidenceConfidence]):
    """

    page: Union[Unset, float] = UNSET
    quote: Union[Unset, str] = UNSET
    confidence: Union[Unset, ExtractionEvidenceConfidence] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        page = self.page

        quote = self.quote

        confidence: Union[Unset, str] = UNSET
        if not isinstance(self.confidence, Unset):
            confidence = self.confidence

        field_dict: Dict[str, Any] = {}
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
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        page = d.pop("page", UNSET)

        quote = d.pop("quote", UNSET)

        _confidence = d.pop("confidence", UNSET)
        confidence: Union[Unset, ExtractionEvidenceConfidence]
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
    def additional_keys(self) -> List[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
