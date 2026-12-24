from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.sourcing_comparison_field_scoring import (
    SourcingComparisonFieldScoring,
    check_sourcing_comparison_field_scoring,
)
from ..models.sourcing_comparison_field_type import (
    SourcingComparisonFieldType,
    check_sourcing_comparison_field_type,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.question_option import QuestionOption
    from ..models.sourcing_comparison_answer import SourcingComparisonAnswer
    from ..models.sourcing_comparison_field_option_points import (
        SourcingComparisonFieldOptionPoints,
    )


T = TypeVar("T", bound="SourcingComparisonField")


@_attrs_define
class SourcingComparisonField:
    """
    Attributes:
        field_id (str | Unset):
        label (str | Unset):
        type_ (SourcingComparisonFieldType | Unset):
        section (str | Unset):
        options (list[QuestionOption] | Unset):
        weight (float | Unset):
        scoring (SourcingComparisonFieldScoring | Unset):
        option_points (SourcingComparisonFieldOptionPoints | Unset):
        answers (list[SourcingComparisonAnswer] | Unset):
    """

    field_id: str | Unset = UNSET
    label: str | Unset = UNSET
    type_: SourcingComparisonFieldType | Unset = UNSET
    section: str | Unset = UNSET
    options: list[QuestionOption] | Unset = UNSET
    weight: float | Unset = UNSET
    scoring: SourcingComparisonFieldScoring | Unset = UNSET
    option_points: SourcingComparisonFieldOptionPoints | Unset = UNSET
    answers: list[SourcingComparisonAnswer] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_id = self.field_id

        label = self.label

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        section = self.section

        options: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = []
            for options_item_data in self.options:
                options_item = options_item_data.to_dict()
                options.append(options_item)

        weight = self.weight

        scoring: str | Unset = UNSET
        if not isinstance(self.scoring, Unset):
            scoring = self.scoring

        option_points: dict[str, Any] | Unset = UNSET
        if not isinstance(self.option_points, Unset):
            option_points = self.option_points.to_dict()

        answers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.answers, Unset):
            answers = []
            for answers_item_data in self.answers:
                answers_item = answers_item_data.to_dict()
                answers.append(answers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_id is not UNSET:
            field_dict["fieldId"] = field_id
        if label is not UNSET:
            field_dict["label"] = label
        if type_ is not UNSET:
            field_dict["type"] = type_
        if section is not UNSET:
            field_dict["section"] = section
        if options is not UNSET:
            field_dict["options"] = options
        if weight is not UNSET:
            field_dict["weight"] = weight
        if scoring is not UNSET:
            field_dict["scoring"] = scoring
        if option_points is not UNSET:
            field_dict["optionPoints"] = option_points
        if answers is not UNSET:
            field_dict["answers"] = answers

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.question_option import QuestionOption
        from ..models.sourcing_comparison_answer import SourcingComparisonAnswer
        from ..models.sourcing_comparison_field_option_points import (
            SourcingComparisonFieldOptionPoints,
        )

        d = dict(src_dict)
        field_id = d.pop("fieldId", UNSET)

        label = d.pop("label", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: SourcingComparisonFieldType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_sourcing_comparison_field_type(_type_)

        section = d.pop("section", UNSET)

        _options = d.pop("options", UNSET)
        options: list[QuestionOption] | Unset = UNSET
        if _options is not UNSET:
            options = []
            for options_item_data in _options:
                options_item = QuestionOption.from_dict(options_item_data)

                options.append(options_item)

        weight = d.pop("weight", UNSET)

        _scoring = d.pop("scoring", UNSET)
        scoring: SourcingComparisonFieldScoring | Unset
        if isinstance(_scoring, Unset):
            scoring = UNSET
        else:
            scoring = check_sourcing_comparison_field_scoring(_scoring)

        _option_points = d.pop("optionPoints", UNSET)
        option_points: SourcingComparisonFieldOptionPoints | Unset
        if isinstance(_option_points, Unset):
            option_points = UNSET
        else:
            option_points = SourcingComparisonFieldOptionPoints.from_dict(
                _option_points
            )

        _answers = d.pop("answers", UNSET)
        answers: list[SourcingComparisonAnswer] | Unset = UNSET
        if _answers is not UNSET:
            answers = []
            for answers_item_data in _answers:
                answers_item = SourcingComparisonAnswer.from_dict(answers_item_data)

                answers.append(answers_item)

        sourcing_comparison_field = cls(
            field_id=field_id,
            label=label,
            type_=type_,
            section=section,
            options=options,
            weight=weight,
            scoring=scoring,
            option_points=option_points,
            answers=answers,
        )

        sourcing_comparison_field.additional_properties = d
        return sourcing_comparison_field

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
