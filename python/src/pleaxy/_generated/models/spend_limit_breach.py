from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.spend_limit_breach_subject import (
    SpendLimitBreachSubject,
    check_spend_limit_breach_subject,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_fx import ApprovalFx


T = TypeVar("T", bound="SpendLimitBreach")


@_attrs_define
class SpendLimitBreach:
    """
    Attributes:
        employee_key (str | Unset):
        employee_name (str | Unset):
        limit_amount (float | Unset):
        limit_currency (str | Unset):
        fx (ApprovalFx | Unset):
        subject (SpendLimitBreachSubject | Unset):
        applied (bool | Unset):
    """

    employee_key: str | Unset = UNSET
    employee_name: str | Unset = UNSET
    limit_amount: float | Unset = UNSET
    limit_currency: str | Unset = UNSET
    fx: ApprovalFx | Unset = UNSET
    subject: SpendLimitBreachSubject | Unset = UNSET
    applied: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        employee_key = self.employee_key

        employee_name = self.employee_name

        limit_amount = self.limit_amount

        limit_currency = self.limit_currency

        fx: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fx, Unset):
            fx = self.fx.to_dict()

        subject: str | Unset = UNSET
        if not isinstance(self.subject, Unset):
            subject = self.subject

        applied = self.applied

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if employee_key is not UNSET:
            field_dict["employeeKey"] = employee_key
        if employee_name is not UNSET:
            field_dict["employeeName"] = employee_name
        if limit_amount is not UNSET:
            field_dict["limitAmount"] = limit_amount
        if limit_currency is not UNSET:
            field_dict["limitCurrency"] = limit_currency
        if fx is not UNSET:
            field_dict["fx"] = fx
        if subject is not UNSET:
            field_dict["subject"] = subject
        if applied is not UNSET:
            field_dict["applied"] = applied

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_fx import ApprovalFx

        d = dict(src_dict)
        employee_key = d.pop("employeeKey", UNSET)

        employee_name = d.pop("employeeName", UNSET)

        limit_amount = d.pop("limitAmount", UNSET)

        limit_currency = d.pop("limitCurrency", UNSET)

        _fx = d.pop("fx", UNSET)
        fx: ApprovalFx | Unset
        if isinstance(_fx, Unset):
            fx = UNSET
        else:
            fx = ApprovalFx.from_dict(_fx)

        _subject = d.pop("subject", UNSET)
        subject: SpendLimitBreachSubject | Unset
        if isinstance(_subject, Unset):
            subject = UNSET
        else:
            subject = check_spend_limit_breach_subject(_subject)

        applied = d.pop("applied", UNSET)

        spend_limit_breach = cls(
            employee_key=employee_key,
            employee_name=employee_name,
            limit_amount=limit_amount,
            limit_currency=limit_currency,
            fx=fx,
            subject=subject,
            applied=applied,
        )

        spend_limit_breach.additional_properties = d
        return spend_limit_breach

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
