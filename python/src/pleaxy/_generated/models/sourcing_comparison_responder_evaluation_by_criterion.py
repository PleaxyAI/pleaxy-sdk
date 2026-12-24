from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

if TYPE_CHECKING:
    from ..models.sourcing_evaluation_aggregate import SourcingEvaluationAggregate


T = TypeVar("T", bound="SourcingComparisonResponderEvaluationByCriterion")


@_attrs_define
class SourcingComparisonResponderEvaluationByCriterion:
    """ """

    additional_properties: dict[str, SourcingEvaluationAggregate] = _attrs_field(
        init=False, factory=dict
    )

    def to_dict(self) -> dict[str, Any]:

        field_dict: dict[str, Any] = {}
        for prop_name, prop in self.additional_properties.items():
            field_dict[prop_name] = prop.to_dict()

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sourcing_evaluation_aggregate import SourcingEvaluationAggregate

        d = dict(src_dict)
        sourcing_comparison_responder_evaluation_by_criterion = cls()

        additional_properties = {}
        for prop_name, prop_dict in d.items():
            additional_property = SourcingEvaluationAggregate.from_dict(prop_dict)

            additional_properties[prop_name] = additional_property

        sourcing_comparison_responder_evaluation_by_criterion.additional_properties = (
            additional_properties
        )
        return sourcing_comparison_responder_evaluation_by_criterion

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> SourcingEvaluationAggregate:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: SourcingEvaluationAggregate) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
