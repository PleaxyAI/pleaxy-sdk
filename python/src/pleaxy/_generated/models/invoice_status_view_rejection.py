from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invoice_status_view_rejection_reason_code import (
    InvoiceStatusViewRejectionReasonCode,
    check_invoice_status_view_rejection_reason_code,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="InvoiceStatusViewRejection")


@_attrs_define
class InvoiceStatusViewRejection:
    """
    Attributes:
        reason_code (InvoiceStatusViewRejectionReasonCode | Unset):
        reason (str | Unset):
        at (str | Unset):
    """

    reason_code: InvoiceStatusViewRejectionReasonCode | Unset = UNSET
    reason: str | Unset = UNSET
    at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason_code: str | Unset = UNSET
        if not isinstance(self.reason_code, Unset):
            reason_code = self.reason_code

        reason = self.reason

        at = self.at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if reason_code is not UNSET:
            field_dict["reasonCode"] = reason_code
        if reason is not UNSET:
            field_dict["reason"] = reason
        if at is not UNSET:
            field_dict["at"] = at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _reason_code = d.pop("reasonCode", UNSET)
        reason_code: InvoiceStatusViewRejectionReasonCode | Unset
        if isinstance(_reason_code, Unset):
            reason_code = UNSET
        else:
            reason_code = check_invoice_status_view_rejection_reason_code(_reason_code)

        reason = d.pop("reason", UNSET)

        at = d.pop("at", UNSET)

        invoice_status_view_rejection = cls(
            reason_code=reason_code,
            reason=reason,
            at=at,
        )

        invoice_status_view_rejection.additional_properties = d
        return invoice_status_view_rejection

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
