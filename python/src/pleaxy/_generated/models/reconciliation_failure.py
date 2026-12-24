from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.reconciliation_failure_check import (
    ReconciliationFailureCheck,
    check_reconciliation_failure_check,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReconciliationFailure")


@_attrs_define
class ReconciliationFailure:
    """
    Attributes:
        check (ReconciliationFailureCheck | Unset):
        code (str | Unset):
        invoice_line (float | Unset):
        order_line (float | Unset):
        agreement_id (str | Unset):
        agreement_version (float | Unset):
        allowed (str | Unset):
        billed (str | Unset):
    """

    check: ReconciliationFailureCheck | Unset = UNSET
    code: str | Unset = UNSET
    invoice_line: float | Unset = UNSET
    order_line: float | Unset = UNSET
    agreement_id: str | Unset = UNSET
    agreement_version: float | Unset = UNSET
    allowed: str | Unset = UNSET
    billed: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        check: str | Unset = UNSET
        if not isinstance(self.check, Unset):
            check = self.check

        code = self.code

        invoice_line = self.invoice_line

        order_line = self.order_line

        agreement_id = self.agreement_id

        agreement_version = self.agreement_version

        allowed = self.allowed

        billed = self.billed

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if check is not UNSET:
            field_dict["check"] = check
        if code is not UNSET:
            field_dict["code"] = code
        if invoice_line is not UNSET:
            field_dict["invoice_line"] = invoice_line
        if order_line is not UNSET:
            field_dict["order_line"] = order_line
        if agreement_id is not UNSET:
            field_dict["agreement_id"] = agreement_id
        if agreement_version is not UNSET:
            field_dict["agreement_version"] = agreement_version
        if allowed is not UNSET:
            field_dict["allowed"] = allowed
        if billed is not UNSET:
            field_dict["billed"] = billed

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _check = d.pop("check", UNSET)
        check: ReconciliationFailureCheck | Unset
        if isinstance(_check, Unset):
            check = UNSET
        else:
            check = check_reconciliation_failure_check(_check)

        code = d.pop("code", UNSET)

        invoice_line = d.pop("invoice_line", UNSET)

        order_line = d.pop("order_line", UNSET)

        agreement_id = d.pop("agreement_id", UNSET)

        agreement_version = d.pop("agreement_version", UNSET)

        allowed = d.pop("allowed", UNSET)

        billed = d.pop("billed", UNSET)

        reconciliation_failure = cls(
            check=check,
            code=code,
            invoice_line=invoice_line,
            order_line=order_line,
            agreement_id=agreement_id,
            agreement_version=agreement_version,
            allowed=allowed,
            billed=billed,
        )

        reconciliation_failure.additional_properties = d
        return reconciliation_failure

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
