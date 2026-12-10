from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.extraction_evidence import ExtractionEvidence


T = TypeVar("T", bound="ReceiptReadingDocumentNumber")


@_attrs_define
class ReceiptReadingDocumentNumber:
    """
    Attributes:
        value (Union[None, Unset, str]):
        evidence (Union[Unset, ExtractionEvidence]):
    """

    value: Union[None, Unset, str] = UNSET
    evidence: Union[Unset, "ExtractionEvidence"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        value: Union[None, Unset, str]
        if isinstance(self.value, Unset):
            value = UNSET
        else:
            value = self.value

        evidence: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.evidence, Unset):
            evidence = self.evidence.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if value is not UNSET:
            field_dict["value"] = value
        if evidence is not UNSET:
            field_dict["evidence"] = evidence

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.extraction_evidence import ExtractionEvidence

        d = src_dict.copy()

        def _parse_value(data: object) -> Union[None, Unset, str]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, str], data)

        value = _parse_value(d.pop("value", UNSET))

        _evidence = d.pop("evidence", UNSET)
        evidence: Union[Unset, ExtractionEvidence]
        if isinstance(_evidence, Unset):
            evidence = UNSET
        else:
            evidence = ExtractionEvidence.from_dict(_evidence)

        receipt_reading_document_number = cls(
            value=value,
            evidence=evidence,
        )

        receipt_reading_document_number.additional_properties = d
        return receipt_reading_document_number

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
