from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
        owed (Union[Unset, float]):
        given (Union[Unset, float]):
        percent_owed (Union[Unset, float]):
        applied (Union[Unset, float]):
        per (Union[Unset, BillingAuditFindingFixedDiscountPer]):
        start (Union[Unset, str]):
        end (Union[Unset, str]):
    """

    owed: Union[Unset, float] = UNSET
    given: Union[Unset, float] = UNSET
    percent_owed: Union[Unset, float] = UNSET
    applied: Union[Unset, float] = UNSET
    per: Union[Unset, BillingAuditFindingFixedDiscountPer] = UNSET
    start: Union[Unset, str] = UNSET
    end: Union[Unset, str] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        owed = self.owed

        given = self.given

        percent_owed = self.percent_owed

        applied = self.applied

        per: Union[Unset, str] = UNSET
        if not isinstance(self.per, Unset):
            per = self.per

        start = self.start

        end = self.end

        field_dict: Dict[str, Any] = {}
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
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        owed = d.pop("owed", UNSET)

        given = d.pop("given", UNSET)

        percent_owed = d.pop("percentOwed", UNSET)

        applied = d.pop("applied", UNSET)

        _per = d.pop("per", UNSET)
        per: Union[Unset, BillingAuditFindingFixedDiscountPer]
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
