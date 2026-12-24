from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_attribution_response_unattributed_item import (
        AiAttributionResponseUnattributedItem,
    )
    from ..models.ai_attribution_response_unmatched_values_item import (
        AiAttributionResponseUnmatchedValuesItem,
    )
    from ..models.ai_attribution_rule_view import AiAttributionRuleView


T = TypeVar("T", bound="AiAttributionResponse")


@_attrs_define
class AiAttributionResponse:
    """
    Attributes:
        period (str | Unset):
        rules (list[AiAttributionRuleView] | Unset):
        version (float | Unset):
        updated_at (str | Unset):
        unattributed (list[AiAttributionResponseUnattributedItem] | Unset):
        unmatched_values (list[AiAttributionResponseUnmatchedValuesItem] | Unset):
    """

    period: str | Unset = UNSET
    rules: list[AiAttributionRuleView] | Unset = UNSET
    version: float | Unset = UNSET
    updated_at: str | Unset = UNSET
    unattributed: list[AiAttributionResponseUnattributedItem] | Unset = UNSET
    unmatched_values: list[AiAttributionResponseUnmatchedValuesItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period = self.period

        rules: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rules, Unset):
            rules = []
            for rules_item_data in self.rules:
                rules_item = rules_item_data.to_dict()
                rules.append(rules_item)

        version = self.version

        updated_at = self.updated_at

        unattributed: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.unattributed, Unset):
            unattributed = []
            for unattributed_item_data in self.unattributed:
                unattributed_item = unattributed_item_data.to_dict()
                unattributed.append(unattributed_item)

        unmatched_values: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.unmatched_values, Unset):
            unmatched_values = []
            for unmatched_values_item_data in self.unmatched_values:
                unmatched_values_item = unmatched_values_item_data.to_dict()
                unmatched_values.append(unmatched_values_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if period is not UNSET:
            field_dict["period"] = period
        if rules is not UNSET:
            field_dict["rules"] = rules
        if version is not UNSET:
            field_dict["version"] = version
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if unattributed is not UNSET:
            field_dict["unattributed"] = unattributed
        if unmatched_values is not UNSET:
            field_dict["unmatchedValues"] = unmatched_values

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ai_attribution_response_unattributed_item import (
            AiAttributionResponseUnattributedItem,
        )
        from ..models.ai_attribution_response_unmatched_values_item import (
            AiAttributionResponseUnmatchedValuesItem,
        )
        from ..models.ai_attribution_rule_view import AiAttributionRuleView

        d = dict(src_dict)
        period = d.pop("period", UNSET)

        _rules = d.pop("rules", UNSET)
        rules: list[AiAttributionRuleView] | Unset = UNSET
        if _rules is not UNSET:
            rules = []
            for rules_item_data in _rules:
                rules_item = AiAttributionRuleView.from_dict(rules_item_data)

                rules.append(rules_item)

        version = d.pop("version", UNSET)

        updated_at = d.pop("updatedAt", UNSET)

        _unattributed = d.pop("unattributed", UNSET)
        unattributed: list[AiAttributionResponseUnattributedItem] | Unset = UNSET
        if _unattributed is not UNSET:
            unattributed = []
            for unattributed_item_data in _unattributed:
                unattributed_item = AiAttributionResponseUnattributedItem.from_dict(
                    unattributed_item_data
                )

                unattributed.append(unattributed_item)

        _unmatched_values = d.pop("unmatchedValues", UNSET)
        unmatched_values: list[AiAttributionResponseUnmatchedValuesItem] | Unset = UNSET
        if _unmatched_values is not UNSET:
            unmatched_values = []
            for unmatched_values_item_data in _unmatched_values:
                unmatched_values_item = (
                    AiAttributionResponseUnmatchedValuesItem.from_dict(
                        unmatched_values_item_data
                    )
                )

                unmatched_values.append(unmatched_values_item)

        ai_attribution_response = cls(
            period=period,
            rules=rules,
            version=version,
            updated_at=updated_at,
            unattributed=unattributed,
            unmatched_values=unmatched_values,
        )

        ai_attribution_response.additional_properties = d
        return ai_attribution_response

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
