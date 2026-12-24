from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.billing_audit_clause_kind import (
    BillingAuditClauseKind,
    check_billing_audit_clause_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="BillingAuditClause")


@_attrs_define
class BillingAuditClause:
    """
    Attributes:
        contract_id (str | Unset):
        contract_title (str | Unset):
        supplier (str | Unset):
        kind (BillingAuditClauseKind | Unset):
        summary (str | Unset):
        page (float | Unset):
        quote (str | Unset):
        checked_percent (float | Unset):
        tracked (bool | Unset):
        checked (bool | Unset):
    """

    contract_id: str | Unset = UNSET
    contract_title: str | Unset = UNSET
    supplier: str | Unset = UNSET
    kind: BillingAuditClauseKind | Unset = UNSET
    summary: str | Unset = UNSET
    page: float | Unset = UNSET
    quote: str | Unset = UNSET
    checked_percent: float | Unset = UNSET
    tracked: bool | Unset = UNSET
    checked: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        contract_id = self.contract_id

        contract_title = self.contract_title

        supplier = self.supplier

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        summary = self.summary

        page = self.page

        quote = self.quote

        checked_percent = self.checked_percent

        tracked = self.tracked

        checked = self.checked

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if contract_title is not UNSET:
            field_dict["contractTitle"] = contract_title
        if supplier is not UNSET:
            field_dict["supplier"] = supplier
        if kind is not UNSET:
            field_dict["kind"] = kind
        if summary is not UNSET:
            field_dict["summary"] = summary
        if page is not UNSET:
            field_dict["page"] = page
        if quote is not UNSET:
            field_dict["quote"] = quote
        if checked_percent is not UNSET:
            field_dict["checkedPercent"] = checked_percent
        if tracked is not UNSET:
            field_dict["tracked"] = tracked
        if checked is not UNSET:
            field_dict["checked"] = checked

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        contract_id = d.pop("contractId", UNSET)

        contract_title = d.pop("contractTitle", UNSET)

        supplier = d.pop("supplier", UNSET)

        _kind = d.pop("kind", UNSET)
        kind: BillingAuditClauseKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_billing_audit_clause_kind(_kind)

        summary = d.pop("summary", UNSET)

        page = d.pop("page", UNSET)

        quote = d.pop("quote", UNSET)

        checked_percent = d.pop("checkedPercent", UNSET)

        tracked = d.pop("tracked", UNSET)

        checked = d.pop("checked", UNSET)

        billing_audit_clause = cls(
            contract_id=contract_id,
            contract_title=contract_title,
            supplier=supplier,
            kind=kind,
            summary=summary,
            page=page,
            quote=quote,
            checked_percent=checked_percent,
            tracked=tracked,
            checked=checked,
        )

        billing_audit_clause.additional_properties = d
        return billing_audit_clause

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
