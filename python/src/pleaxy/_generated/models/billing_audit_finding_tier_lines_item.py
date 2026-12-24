from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="BillingAuditFindingTierLinesItem")


@_attrs_define
class BillingAuditFindingTierLinesItem:
    """
    Attributes:
        invoice_line (float | Unset):
        allowed (float | Unset):
        billed (float | Unset):
    """

    invoice_line: float | Unset = UNSET
    allowed: float | Unset = UNSET
    billed: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoice_line = self.invoice_line

        allowed = self.allowed

        billed = self.billed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoice_line is not UNSET:
            field_dict["invoiceLine"] = invoice_line
        if allowed is not UNSET:
            field_dict["allowed"] = allowed
        if billed is not UNSET:
            field_dict["billed"] = billed

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        invoice_line = d.pop("invoiceLine", UNSET)

        allowed = d.pop("allowed", UNSET)

        billed = d.pop("billed", UNSET)

        billing_audit_finding_tier_lines_item = cls(
            invoice_line=invoice_line,
            allowed=allowed,
            billed=billed,
        )

        billing_audit_finding_tier_lines_item.additional_properties = d
        return billing_audit_finding_tier_lines_item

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
