from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.sourcing_comparison_status import (
    SourcingComparisonStatus,
    check_sourcing_comparison_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sourcing_comparison_declined_item import (
        SourcingComparisonDeclinedItem,
    )
    from ..models.sourcing_comparison_evaluation import SourcingComparisonEvaluation
    from ..models.sourcing_comparison_line import SourcingComparisonLine
    from ..models.sourcing_comparison_lowest_total_type_0 import (
        SourcingComparisonLowestTotalType0,
    )
    from ..models.sourcing_comparison_no_answer_item import (
        SourcingComparisonNoAnswerItem,
    )
    from ..models.sourcing_comparison_questionnaire import (
        SourcingComparisonQuestionnaire,
    )
    from ..models.sourcing_comparison_responder import SourcingComparisonResponder
    from ..models.sourcing_criterion import SourcingCriterion


T = TypeVar("T", bound="SourcingComparison")


@_attrs_define
class SourcingComparison:
    """
    Attributes:
        rfq_id (str | Unset):
        status (SourcingComparisonStatus | Unset):
        currency (str | Unset):
        today (str | Unset):
        lines (list[SourcingComparisonLine] | Unset):
        responders (list[SourcingComparisonResponder] | Unset):
        lowest_total (None | SourcingComparisonLowestTotalType0 | Unset):
        declined (list[SourcingComparisonDeclinedItem] | Unset):
        no_answer (list[SourcingComparisonNoAnswerItem] | Unset):
        questionnaire (SourcingComparisonQuestionnaire | Unset):
        round_ (float | Unset):
        rounds (float | Unset):
        criteria (list[SourcingCriterion] | Unset):
        evaluation (SourcingComparisonEvaluation | Unset):
    """

    rfq_id: str | Unset = UNSET
    status: SourcingComparisonStatus | Unset = UNSET
    currency: str | Unset = UNSET
    today: str | Unset = UNSET
    lines: list[SourcingComparisonLine] | Unset = UNSET
    responders: list[SourcingComparisonResponder] | Unset = UNSET
    lowest_total: None | SourcingComparisonLowestTotalType0 | Unset = UNSET
    declined: list[SourcingComparisonDeclinedItem] | Unset = UNSET
    no_answer: list[SourcingComparisonNoAnswerItem] | Unset = UNSET
    questionnaire: SourcingComparisonQuestionnaire | Unset = UNSET
    round_: float | Unset = UNSET
    rounds: float | Unset = UNSET
    criteria: list[SourcingCriterion] | Unset = UNSET
    evaluation: SourcingComparisonEvaluation | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.sourcing_comparison_lowest_total_type_0 import (
            SourcingComparisonLowestTotalType0,
        )

        rfq_id = self.rfq_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        currency = self.currency

        today = self.today

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        responders: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.responders, Unset):
            responders = []
            for responders_item_data in self.responders:
                responders_item = responders_item_data.to_dict()
                responders.append(responders_item)

        lowest_total: dict[str, Any] | None | Unset
        if isinstance(self.lowest_total, Unset):
            lowest_total = UNSET
        elif isinstance(self.lowest_total, SourcingComparisonLowestTotalType0):
            lowest_total = self.lowest_total.to_dict()
        else:
            lowest_total = self.lowest_total

        declined: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.declined, Unset):
            declined = []
            for declined_item_data in self.declined:
                declined_item = declined_item_data.to_dict()
                declined.append(declined_item)

        no_answer: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.no_answer, Unset):
            no_answer = []
            for no_answer_item_data in self.no_answer:
                no_answer_item = no_answer_item_data.to_dict()
                no_answer.append(no_answer_item)

        questionnaire: dict[str, Any] | Unset = UNSET
        if not isinstance(self.questionnaire, Unset):
            questionnaire = self.questionnaire.to_dict()

        round_ = self.round_

        rounds = self.rounds

        criteria: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.criteria, Unset):
            criteria = []
            for criteria_item_data in self.criteria:
                criteria_item = criteria_item_data.to_dict()
                criteria.append(criteria_item)

        evaluation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.evaluation, Unset):
            evaluation = self.evaluation.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if rfq_id is not UNSET:
            field_dict["rfqId"] = rfq_id
        if status is not UNSET:
            field_dict["status"] = status
        if currency is not UNSET:
            field_dict["currency"] = currency
        if today is not UNSET:
            field_dict["today"] = today
        if lines is not UNSET:
            field_dict["lines"] = lines
        if responders is not UNSET:
            field_dict["responders"] = responders
        if lowest_total is not UNSET:
            field_dict["lowestTotal"] = lowest_total
        if declined is not UNSET:
            field_dict["declined"] = declined
        if no_answer is not UNSET:
            field_dict["noAnswer"] = no_answer
        if questionnaire is not UNSET:
            field_dict["questionnaire"] = questionnaire
        if round_ is not UNSET:
            field_dict["round"] = round_
        if rounds is not UNSET:
            field_dict["rounds"] = rounds
        if criteria is not UNSET:
            field_dict["criteria"] = criteria
        if evaluation is not UNSET:
            field_dict["evaluation"] = evaluation

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sourcing_comparison_declined_item import (
            SourcingComparisonDeclinedItem,
        )
        from ..models.sourcing_comparison_evaluation import SourcingComparisonEvaluation
        from ..models.sourcing_comparison_line import SourcingComparisonLine
        from ..models.sourcing_comparison_lowest_total_type_0 import (
            SourcingComparisonLowestTotalType0,
        )
        from ..models.sourcing_comparison_no_answer_item import (
            SourcingComparisonNoAnswerItem,
        )
        from ..models.sourcing_comparison_questionnaire import (
            SourcingComparisonQuestionnaire,
        )
        from ..models.sourcing_comparison_responder import SourcingComparisonResponder
        from ..models.sourcing_criterion import SourcingCriterion

        d = dict(src_dict)
        rfq_id = d.pop("rfqId", UNSET)

        _status = d.pop("status", UNSET)
        status: SourcingComparisonStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_sourcing_comparison_status(_status)

        currency = d.pop("currency", UNSET)

        today = d.pop("today", UNSET)

        _lines = d.pop("lines", UNSET)
        lines: list[SourcingComparisonLine] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = SourcingComparisonLine.from_dict(lines_item_data)

                lines.append(lines_item)

        _responders = d.pop("responders", UNSET)
        responders: list[SourcingComparisonResponder] | Unset = UNSET
        if _responders is not UNSET:
            responders = []
            for responders_item_data in _responders:
                responders_item = SourcingComparisonResponder.from_dict(
                    responders_item_data
                )

                responders.append(responders_item)

        def _parse_lowest_total(
            data: object,
        ) -> None | SourcingComparisonLowestTotalType0 | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                lowest_total_type_0 = SourcingComparisonLowestTotalType0.from_dict(data)

                return lowest_total_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            return cast(None | SourcingComparisonLowestTotalType0 | Unset, data)

        lowest_total = _parse_lowest_total(d.pop("lowestTotal", UNSET))

        _declined = d.pop("declined", UNSET)
        declined: list[SourcingComparisonDeclinedItem] | Unset = UNSET
        if _declined is not UNSET:
            declined = []
            for declined_item_data in _declined:
                declined_item = SourcingComparisonDeclinedItem.from_dict(
                    declined_item_data
                )

                declined.append(declined_item)

        _no_answer = d.pop("noAnswer", UNSET)
        no_answer: list[SourcingComparisonNoAnswerItem] | Unset = UNSET
        if _no_answer is not UNSET:
            no_answer = []
            for no_answer_item_data in _no_answer:
                no_answer_item = SourcingComparisonNoAnswerItem.from_dict(
                    no_answer_item_data
                )

                no_answer.append(no_answer_item)

        _questionnaire = d.pop("questionnaire", UNSET)
        questionnaire: SourcingComparisonQuestionnaire | Unset
        if isinstance(_questionnaire, Unset):
            questionnaire = UNSET
        else:
            questionnaire = SourcingComparisonQuestionnaire.from_dict(_questionnaire)

        round_ = d.pop("round", UNSET)

        rounds = d.pop("rounds", UNSET)

        _criteria = d.pop("criteria", UNSET)
        criteria: list[SourcingCriterion] | Unset = UNSET
        if _criteria is not UNSET:
            criteria = []
            for criteria_item_data in _criteria:
                criteria_item = SourcingCriterion.from_dict(criteria_item_data)

                criteria.append(criteria_item)

        _evaluation = d.pop("evaluation", UNSET)
        evaluation: SourcingComparisonEvaluation | Unset
        if isinstance(_evaluation, Unset):
            evaluation = UNSET
        else:
            evaluation = SourcingComparisonEvaluation.from_dict(_evaluation)

        sourcing_comparison = cls(
            rfq_id=rfq_id,
            status=status,
            currency=currency,
            today=today,
            lines=lines,
            responders=responders,
            lowest_total=lowest_total,
            declined=declined,
            no_answer=no_answer,
            questionnaire=questionnaire,
            round_=round_,
            rounds=rounds,
            criteria=criteria,
            evaluation=evaluation,
        )

        sourcing_comparison.additional_properties = d
        return sourcing_comparison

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
