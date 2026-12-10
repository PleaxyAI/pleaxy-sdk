from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.extraction_evidence import ExtractionEvidence


T = TypeVar("T", bound="ReadDeliveredLine")


@_attrs_define
class ReadDeliveredLine:
    """
    Attributes:
        description (Union[Unset, str]):
        sku (Union[Unset, str]):
        qty (Union[Unset, float]):
        unit (Union[Unset, str]):
        issue (Union[Unset, str]):
        order_line_no (Union[Unset, float]):
        evidence (Union[Unset, ExtractionEvidence]):
    """

    description: Union[Unset, str] = UNSET
    sku: Union[Unset, str] = UNSET
    qty: Union[Unset, float] = UNSET
    unit: Union[Unset, str] = UNSET
    issue: Union[Unset, str] = UNSET
    order_line_no: Union[Unset, float] = UNSET
    evidence: Union[Unset, "ExtractionEvidence"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        description = self.description

        sku = self.sku

        qty = self.qty

        unit = self.unit

        issue = self.issue

        order_line_no = self.order_line_no

        evidence: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.evidence, Unset):
            evidence = self.evidence.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if description is not UNSET:
            field_dict["description"] = description
        if sku is not UNSET:
            field_dict["sku"] = sku
        if qty is not UNSET:
            field_dict["qty"] = qty
        if unit is not UNSET:
            field_dict["unit"] = unit
        if issue is not UNSET:
            field_dict["issue"] = issue
        if order_line_no is not UNSET:
            field_dict["orderLineNo"] = order_line_no
        if evidence is not UNSET:
            field_dict["evidence"] = evidence

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.extraction_evidence import ExtractionEvidence

        d = src_dict.copy()
        description = d.pop("description", UNSET)

        sku = d.pop("sku", UNSET)

        qty = d.pop("qty", UNSET)

        unit = d.pop("unit", UNSET)

        issue = d.pop("issue", UNSET)

        order_line_no = d.pop("orderLineNo", UNSET)

        _evidence = d.pop("evidence", UNSET)
        evidence: Union[Unset, ExtractionEvidence]
        if isinstance(_evidence, Unset):
            evidence = UNSET
        else:
            evidence = ExtractionEvidence.from_dict(_evidence)

        read_delivered_line = cls(
            description=description,
            sku=sku,
            qty=qty,
            unit=unit,
            issue=issue,
            order_line_no=order_line_no,
            evidence=evidence,
        )

        read_delivered_line.additional_properties = d
        return read_delivered_line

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
