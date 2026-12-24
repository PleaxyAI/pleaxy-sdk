from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.approval_routing_budget_period_kind import (
    ApprovalRoutingBudgetPeriodKind,
    check_approval_routing_budget_period_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ApprovalRoutingBudgetPeriod")


@_attrs_define
class ApprovalRoutingBudgetPeriod:
    """
    Attributes:
        kind (ApprovalRoutingBudgetPeriodKind | Unset):
        start (str | Unset):
        end (str | Unset):
    """

    kind: ApprovalRoutingBudgetPeriodKind | Unset = UNSET
    start: str | Unset = UNSET
    end: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        start = self.start

        end = self.end

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if start is not UNSET:
            field_dict["start"] = start
        if end is not UNSET:
            field_dict["end"] = end

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: ApprovalRoutingBudgetPeriodKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_approval_routing_budget_period_kind(_kind)

        start = d.pop("start", UNSET)

        end = d.pop("end", UNSET)

        approval_routing_budget_period = cls(
            kind=kind,
            start=start,
            end=end,
        )

        approval_routing_budget_period.additional_properties = d
        return approval_routing_budget_period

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
