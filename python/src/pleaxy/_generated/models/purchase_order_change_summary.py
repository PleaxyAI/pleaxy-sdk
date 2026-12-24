from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.purchase_order_change_summary_outcome import (
    PurchaseOrderChangeSummaryOutcome,
    check_purchase_order_change_summary_outcome,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PurchaseOrderChangeSummary")


@_attrs_define
class PurchaseOrderChangeSummary:
    """
    Attributes:
        version (float | Unset):
        at (str | Unset):
        by (str | Unset):
        by_name (str | Unset):
        amount_from (float | Unset):
        amount_to (float | Unset):
        currency (str | Unset):
        lines_added (float | Unset):
        lines_removed (float | Unset):
        lines_changed (float | Unset):
        outcome (PurchaseOrderChangeSummaryOutcome | Unset):
    """

    version: float | Unset = UNSET
    at: str | Unset = UNSET
    by: str | Unset = UNSET
    by_name: str | Unset = UNSET
    amount_from: float | Unset = UNSET
    amount_to: float | Unset = UNSET
    currency: str | Unset = UNSET
    lines_added: float | Unset = UNSET
    lines_removed: float | Unset = UNSET
    lines_changed: float | Unset = UNSET
    outcome: PurchaseOrderChangeSummaryOutcome | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        version = self.version

        at = self.at

        by = self.by

        by_name = self.by_name

        amount_from = self.amount_from

        amount_to = self.amount_to

        currency = self.currency

        lines_added = self.lines_added

        lines_removed = self.lines_removed

        lines_changed = self.lines_changed

        outcome: str | Unset = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if version is not UNSET:
            field_dict["version"] = version
        if at is not UNSET:
            field_dict["at"] = at
        if by is not UNSET:
            field_dict["by"] = by
        if by_name is not UNSET:
            field_dict["byName"] = by_name
        if amount_from is not UNSET:
            field_dict["amountFrom"] = amount_from
        if amount_to is not UNSET:
            field_dict["amountTo"] = amount_to
        if currency is not UNSET:
            field_dict["currency"] = currency
        if lines_added is not UNSET:
            field_dict["linesAdded"] = lines_added
        if lines_removed is not UNSET:
            field_dict["linesRemoved"] = lines_removed
        if lines_changed is not UNSET:
            field_dict["linesChanged"] = lines_changed
        if outcome is not UNSET:
            field_dict["outcome"] = outcome

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        version = d.pop("version", UNSET)

        at = d.pop("at", UNSET)

        by = d.pop("by", UNSET)

        by_name = d.pop("byName", UNSET)

        amount_from = d.pop("amountFrom", UNSET)

        amount_to = d.pop("amountTo", UNSET)

        currency = d.pop("currency", UNSET)

        lines_added = d.pop("linesAdded", UNSET)

        lines_removed = d.pop("linesRemoved", UNSET)

        lines_changed = d.pop("linesChanged", UNSET)

        _outcome = d.pop("outcome", UNSET)
        outcome: PurchaseOrderChangeSummaryOutcome | Unset
        if isinstance(_outcome, Unset):
            outcome = UNSET
        else:
            outcome = check_purchase_order_change_summary_outcome(_outcome)

        purchase_order_change_summary = cls(
            version=version,
            at=at,
            by=by,
            by_name=by_name,
            amount_from=amount_from,
            amount_to=amount_to,
            currency=currency,
            lines_added=lines_added,
            lines_removed=lines_removed,
            lines_changed=lines_changed,
            outcome=outcome,
        )

        purchase_order_change_summary.additional_properties = d
        return purchase_order_change_summary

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
