from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.approval_routing_touchless_skipped import (
    ApprovalRoutingTouchlessSkipped,
    check_approval_routing_touchless_skipped,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_routing_autonomy import ApprovalRoutingAutonomy
    from ..models.approval_routing_budget import ApprovalRoutingBudget
    from ..models.approval_routing_rule import ApprovalRoutingRule
    from ..models.approval_routing_spend_limit import ApprovalRoutingSpendLimit
    from ..models.approval_routing_step import ApprovalRoutingStep


T = TypeVar("T", bound="ApprovalRouting")


@_attrs_define
class ApprovalRouting:
    """
    Attributes:
        budget (ApprovalRoutingBudget | Unset):
        spend_limit (ApprovalRoutingSpendLimit | Unset):
        rule (ApprovalRoutingRule | Unset):
        autonomy (ApprovalRoutingAutonomy | Unset):
        touchless_skipped (ApprovalRoutingTouchlessSkipped | Unset):
        flagged_answers (list[str] | Unset):
        steps (list[ApprovalRoutingStep] | Unset):
    """

    budget: ApprovalRoutingBudget | Unset = UNSET
    spend_limit: ApprovalRoutingSpendLimit | Unset = UNSET
    rule: ApprovalRoutingRule | Unset = UNSET
    autonomy: ApprovalRoutingAutonomy | Unset = UNSET
    touchless_skipped: ApprovalRoutingTouchlessSkipped | Unset = UNSET
    flagged_answers: list[str] | Unset = UNSET
    steps: list[ApprovalRoutingStep] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        budget: dict[str, Any] | Unset = UNSET
        if not isinstance(self.budget, Unset):
            budget = self.budget.to_dict()

        spend_limit: dict[str, Any] | Unset = UNSET
        if not isinstance(self.spend_limit, Unset):
            spend_limit = self.spend_limit.to_dict()

        rule: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rule, Unset):
            rule = self.rule.to_dict()

        autonomy: dict[str, Any] | Unset = UNSET
        if not isinstance(self.autonomy, Unset):
            autonomy = self.autonomy.to_dict()

        touchless_skipped: str | Unset = UNSET
        if not isinstance(self.touchless_skipped, Unset):
            touchless_skipped = self.touchless_skipped

        flagged_answers: list[str] | Unset = UNSET
        if not isinstance(self.flagged_answers, Unset):
            flagged_answers = self.flagged_answers

        steps: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.steps, Unset):
            steps = []
            for steps_item_data in self.steps:
                steps_item = steps_item_data.to_dict()
                steps.append(steps_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if budget is not UNSET:
            field_dict["budget"] = budget
        if spend_limit is not UNSET:
            field_dict["spendLimit"] = spend_limit
        if rule is not UNSET:
            field_dict["rule"] = rule
        if autonomy is not UNSET:
            field_dict["autonomy"] = autonomy
        if touchless_skipped is not UNSET:
            field_dict["touchlessSkipped"] = touchless_skipped
        if flagged_answers is not UNSET:
            field_dict["flaggedAnswers"] = flagged_answers
        if steps is not UNSET:
            field_dict["steps"] = steps

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_routing_autonomy import ApprovalRoutingAutonomy
        from ..models.approval_routing_budget import ApprovalRoutingBudget
        from ..models.approval_routing_rule import ApprovalRoutingRule
        from ..models.approval_routing_spend_limit import ApprovalRoutingSpendLimit
        from ..models.approval_routing_step import ApprovalRoutingStep

        d = dict(src_dict)
        _budget = d.pop("budget", UNSET)
        budget: ApprovalRoutingBudget | Unset
        if isinstance(_budget, Unset):
            budget = UNSET
        else:
            budget = ApprovalRoutingBudget.from_dict(_budget)

        _spend_limit = d.pop("spendLimit", UNSET)
        spend_limit: ApprovalRoutingSpendLimit | Unset
        if isinstance(_spend_limit, Unset):
            spend_limit = UNSET
        else:
            spend_limit = ApprovalRoutingSpendLimit.from_dict(_spend_limit)

        _rule = d.pop("rule", UNSET)
        rule: ApprovalRoutingRule | Unset
        if isinstance(_rule, Unset):
            rule = UNSET
        else:
            rule = ApprovalRoutingRule.from_dict(_rule)

        _autonomy = d.pop("autonomy", UNSET)
        autonomy: ApprovalRoutingAutonomy | Unset
        if isinstance(_autonomy, Unset):
            autonomy = UNSET
        else:
            autonomy = ApprovalRoutingAutonomy.from_dict(_autonomy)

        _touchless_skipped = d.pop("touchlessSkipped", UNSET)
        touchless_skipped: ApprovalRoutingTouchlessSkipped | Unset
        if isinstance(_touchless_skipped, Unset):
            touchless_skipped = UNSET
        else:
            touchless_skipped = check_approval_routing_touchless_skipped(
                _touchless_skipped
            )

        flagged_answers = cast(list[str], d.pop("flaggedAnswers", UNSET))

        _steps = d.pop("steps", UNSET)
        steps: list[ApprovalRoutingStep] | Unset = UNSET
        if _steps is not UNSET:
            steps = []
            for steps_item_data in _steps:
                steps_item = ApprovalRoutingStep.from_dict(steps_item_data)

                steps.append(steps_item)

        approval_routing = cls(
            budget=budget,
            spend_limit=spend_limit,
            rule=rule,
            autonomy=autonomy,
            touchless_skipped=touchless_skipped,
            flagged_answers=flagged_answers,
            steps=steps,
        )

        approval_routing.additional_properties = d
        return approval_routing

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
