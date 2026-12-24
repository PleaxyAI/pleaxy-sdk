from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.draft_ai_orders_input_scope import (
    DraftAiOrdersInputScope,
    check_draft_ai_orders_input_scope,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="DraftAiOrdersInput")


@_attrs_define
class DraftAiOrdersInput:
    """
    Attributes:
        invoicer_ids (list[str]): The invoicers (cloud accounts or AI provider connections) to draft an order for: the
            ones recommendations lists under uncovered.
        period (str | Unset): The month the orders cover, YYYY-MM. Default this month.
        scope (DraftAiOrdersInputScope | Unset): ai (default): lines per model and meter for the AI usage. account: one
            amount line for everything the cloud account bills, for a cloud account recommendations lists under accounts.
    """

    invoicer_ids: list[str]
    period: str | Unset = UNSET
    scope: DraftAiOrdersInputScope | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoicer_ids = self.invoicer_ids

        period = self.period

        scope: str | Unset = UNSET
        if not isinstance(self.scope, Unset):
            scope = self.scope

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "invoicerIds": invoicer_ids,
            }
        )
        if period is not UNSET:
            field_dict["period"] = period
        if scope is not UNSET:
            field_dict["scope"] = scope

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        invoicer_ids = cast(list[str], d.pop("invoicerIds"))

        period = d.pop("period", UNSET)

        _scope = d.pop("scope", UNSET)
        scope: DraftAiOrdersInputScope | Unset
        if isinstance(_scope, Unset):
            scope = UNSET
        else:
            scope = check_draft_ai_orders_input_scope(_scope)

        draft_ai_orders_input = cls(
            invoicer_ids=invoicer_ids,
            period=period,
            scope=scope,
        )

        draft_ai_orders_input.additional_properties = d
        return draft_ai_orders_input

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
