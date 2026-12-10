from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="RenewalBriefInvoices")


@_attrs_define
class RenewalBriefInvoices:
    """
    Attributes:
        count (Union[Unset, float]):
        with_findings (Union[Unset, float]):
        with_findings_unpaid (Union[Unset, float]):
    """

    count: Union[Unset, float] = UNSET
    with_findings: Union[Unset, float] = UNSET
    with_findings_unpaid: Union[Unset, float] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        count = self.count

        with_findings = self.with_findings

        with_findings_unpaid = self.with_findings_unpaid

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if count is not UNSET:
            field_dict["count"] = count
        if with_findings is not UNSET:
            field_dict["withFindings"] = with_findings
        if with_findings_unpaid is not UNSET:
            field_dict["withFindingsUnpaid"] = with_findings_unpaid

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        count = d.pop("count", UNSET)

        with_findings = d.pop("withFindings", UNSET)

        with_findings_unpaid = d.pop("withFindingsUnpaid", UNSET)

        renewal_brief_invoices = cls(
            count=count,
            with_findings=with_findings,
            with_findings_unpaid=with_findings_unpaid,
        )

        renewal_brief_invoices.additional_properties = d
        return renewal_brief_invoices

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
