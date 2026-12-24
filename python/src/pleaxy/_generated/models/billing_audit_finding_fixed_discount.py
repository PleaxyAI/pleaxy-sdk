from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.billing_audit_finding_fixed_discount_per import (
    BillingAuditFindingFixedDiscountPer,
    check_billing_audit_finding_fixed_discount_per,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="BillingAuditFindingFixedDiscount")


@_attrs_define
class BillingAuditFindingFixedDiscount:
    """
    Attributes:
        owed (float | Unset):
        given (float | Unset):
        percent_owed (float | Unset):
        applied (float | Unset):
        per (BillingAuditFindingFixedDiscountPer | Unset):
        start (str | Unset):
        end (str | Unset):
    """

    owed: float | Unset = UNSET
    given: float | Unset = UNSET
    percent_owed: float | Unset = UNSET
    applied: float | Unset = UNSET
    per: BillingAuditFindingFixedDiscountPer | Unset = UNSET
    start: str | Unset = UNSET
    end: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        owed = self.owed

        given = self.given

        percent_owed = self.percent_owed

        applied = self.applied

        per: str | Unset = UNSET
        if not isinstance(self.per, Unset):
            per = self.per

        start = self.start

        end = self.end

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if owed is not UNSET:
            field_dict["owed"] = owed
        if given is not UNSET:
            field_dict["given"] = given
        if percent_owed is not UNSET:
            field_dict["percentOwed"] = percent_owed
        if applied is not UNSET:
            field_dict["applied"] = applied
        if per is not UNSET:
            field_dict["per"] = per
        if start is not UNSET:
            field_dict["start"] = start
        if end is not UNSET:
            field_dict["end"] = end

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        owed = d.pop("owed", UNSET)

        given = d.pop("given", UNSET)

        percent_owed = d.pop("percentOwed", UNSET)

        applied = d.pop("applied", UNSET)

        _per = d.pop("per", UNSET)
        per: BillingAuditFindingFixedDiscountPer | Unset
        if isinstance(_per, Unset):
            per = UNSET
        else:
            per = check_billing_audit_finding_fixed_discount_per(_per)

        start = d.pop("start", UNSET)

        end = d.pop("end", UNSET)

        billing_audit_finding_fixed_discount = cls(
            owed=owed,
            given=given,
            percent_owed=percent_owed,
            applied=applied,
            per=per,
            start=start,
            end=end,
        )

        billing_audit_finding_fixed_discount.additional_properties = d
        return billing_audit_finding_fixed_discount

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
