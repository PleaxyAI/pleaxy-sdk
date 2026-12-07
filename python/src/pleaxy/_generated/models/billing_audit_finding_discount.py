from typing import Any, Dict, List, Type, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="BillingAuditFindingDiscount")


@_attrs_define
class BillingAuditFindingDiscount:
    """
    Attributes:
        percent (Union[Unset, float]):
        expected (Union[Unset, float]):
        applied (Union[Unset, float]):
        excludes (Union[Unset, List[str]]):
        applies_to (Union[Unset, List[str]]):
        excluded (Union[Unset, float]):
        tiered (Union[Unset, bool]):
        fixed_owed (Union[Unset, float]):
    """

    percent: Union[Unset, float] = UNSET
    expected: Union[Unset, float] = UNSET
    applied: Union[Unset, float] = UNSET
    excludes: Union[Unset, List[str]] = UNSET
    applies_to: Union[Unset, List[str]] = UNSET
    excluded: Union[Unset, float] = UNSET
    tiered: Union[Unset, bool] = UNSET
    fixed_owed: Union[Unset, float] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        percent = self.percent

        expected = self.expected

        applied = self.applied

        excludes: Union[Unset, List[str]] = UNSET
        if not isinstance(self.excludes, Unset):
            excludes = self.excludes

        applies_to: Union[Unset, List[str]] = UNSET
        if not isinstance(self.applies_to, Unset):
            applies_to = self.applies_to

        excluded = self.excluded

        tiered = self.tiered

        fixed_owed = self.fixed_owed

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if percent is not UNSET:
            field_dict["percent"] = percent
        if expected is not UNSET:
            field_dict["expected"] = expected
        if applied is not UNSET:
            field_dict["applied"] = applied
        if excludes is not UNSET:
            field_dict["excludes"] = excludes
        if applies_to is not UNSET:
            field_dict["appliesTo"] = applies_to
        if excluded is not UNSET:
            field_dict["excluded"] = excluded
        if tiered is not UNSET:
            field_dict["tiered"] = tiered
        if fixed_owed is not UNSET:
            field_dict["fixedOwed"] = fixed_owed

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        percent = d.pop("percent", UNSET)

        expected = d.pop("expected", UNSET)

        applied = d.pop("applied", UNSET)

        excludes = cast(List[str], d.pop("excludes", UNSET))

        applies_to = cast(List[str], d.pop("appliesTo", UNSET))

        excluded = d.pop("excluded", UNSET)

        tiered = d.pop("tiered", UNSET)

        fixed_owed = d.pop("fixedOwed", UNSET)

        billing_audit_finding_discount = cls(
            percent=percent,
            expected=expected,
            applied=applied,
            excludes=excludes,
            applies_to=applies_to,
            excluded=excluded,
            tiered=tiered,
            fixed_owed=fixed_owed,
        )

        billing_audit_finding_discount.additional_properties = d
        return billing_audit_finding_discount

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
