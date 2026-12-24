from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_renewal_rule_last_uncovered_run_drafts_item import (
        AiRenewalRuleLastUncoveredRunDraftsItem,
    )


T = TypeVar("T", bound="AiRenewalRuleLastUncoveredRun")


@_attrs_define
class AiRenewalRuleLastUncoveredRun:
    """
    Attributes:
        at (str | Unset):
        period (str | Unset):
        drafts (list[AiRenewalRuleLastUncoveredRunDraftsItem] | Unset):
    """

    at: str | Unset = UNSET
    period: str | Unset = UNSET
    drafts: list[AiRenewalRuleLastUncoveredRunDraftsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at = self.at

        period = self.period

        drafts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.drafts, Unset):
            drafts = []
            for drafts_item_data in self.drafts:
                drafts_item = drafts_item_data.to_dict()
                drafts.append(drafts_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if at is not UNSET:
            field_dict["at"] = at
        if period is not UNSET:
            field_dict["period"] = period
        if drafts is not UNSET:
            field_dict["drafts"] = drafts

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ai_renewal_rule_last_uncovered_run_drafts_item import (
            AiRenewalRuleLastUncoveredRunDraftsItem,
        )

        d = dict(src_dict)
        at = d.pop("at", UNSET)

        period = d.pop("period", UNSET)

        _drafts = d.pop("drafts", UNSET)
        drafts: list[AiRenewalRuleLastUncoveredRunDraftsItem] | Unset = UNSET
        if _drafts is not UNSET:
            drafts = []
            for drafts_item_data in _drafts:
                drafts_item = AiRenewalRuleLastUncoveredRunDraftsItem.from_dict(
                    drafts_item_data
                )

                drafts.append(drafts_item)

        ai_renewal_rule_last_uncovered_run = cls(
            at=at,
            period=period,
            drafts=drafts,
        )

        ai_renewal_rule_last_uncovered_run.additional_properties = d
        return ai_renewal_rule_last_uncovered_run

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
