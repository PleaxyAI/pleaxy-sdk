from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="BillingAuditFindingDiscount")


@_attrs_define
class BillingAuditFindingDiscount:
    """
    Attributes:
        percent (float | Unset):
        expected (float | Unset):
        applied (float | Unset):
        excludes (list[str] | Unset):
        applies_to (list[str] | Unset):
        excluded (float | Unset):
        tiered (bool | Unset):
        fixed_owed (float | Unset):
    """

    percent: float | Unset = UNSET
    expected: float | Unset = UNSET
    applied: float | Unset = UNSET
    excludes: list[str] | Unset = UNSET
    applies_to: list[str] | Unset = UNSET
    excluded: float | Unset = UNSET
    tiered: bool | Unset = UNSET
    fixed_owed: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        percent = self.percent

        expected = self.expected

        applied = self.applied

        excludes: list[str] | Unset = UNSET
        if not isinstance(self.excludes, Unset):
            excludes = self.excludes

        applies_to: list[str] | Unset = UNSET
        if not isinstance(self.applies_to, Unset):
            applies_to = self.applies_to

        excluded = self.excluded

        tiered = self.tiered

        fixed_owed = self.fixed_owed

        field_dict: dict[str, Any] = {}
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
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        percent = d.pop("percent", UNSET)

        expected = d.pop("expected", UNSET)

        applied = d.pop("applied", UNSET)

        excludes = cast(list[str], d.pop("excludes", UNSET))

        applies_to = cast(list[str], d.pop("appliesTo", UNSET))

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
