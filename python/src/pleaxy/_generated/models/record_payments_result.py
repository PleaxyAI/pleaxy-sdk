from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.record_payments_result_results_item import (
        RecordPaymentsResultResultsItem,
    )


T = TypeVar("T", bound="RecordPaymentsResult")


@_attrs_define
class RecordPaymentsResult:
    """
    Attributes:
        results (list[RecordPaymentsResultResultsItem] | Unset):
        recorded (float | Unset):
        already_recorded (float | Unset):
        refused (float | Unset):
    """

    results: list[RecordPaymentsResultResultsItem] | Unset = UNSET
    recorded: float | Unset = UNSET
    already_recorded: float | Unset = UNSET
    refused: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        results: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.results, Unset):
            results = []
            for results_item_data in self.results:
                results_item = results_item_data.to_dict()
                results.append(results_item)

        recorded = self.recorded

        already_recorded = self.already_recorded

        refused = self.refused

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if results is not UNSET:
            field_dict["results"] = results
        if recorded is not UNSET:
            field_dict["recorded"] = recorded
        if already_recorded is not UNSET:
            field_dict["alreadyRecorded"] = already_recorded
        if refused is not UNSET:
            field_dict["refused"] = refused

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.record_payments_result_results_item import (
            RecordPaymentsResultResultsItem,
        )

        d = dict(src_dict)
        _results = d.pop("results", UNSET)
        results: list[RecordPaymentsResultResultsItem] | Unset = UNSET
        if _results is not UNSET:
            results = []
            for results_item_data in _results:
                results_item = RecordPaymentsResultResultsItem.from_dict(
                    results_item_data
                )

                results.append(results_item)

        recorded = d.pop("recorded", UNSET)

        already_recorded = d.pop("alreadyRecorded", UNSET)

        refused = d.pop("refused", UNSET)

        record_payments_result = cls(
            results=results,
            recorded=recorded,
            already_recorded=already_recorded,
            refused=refused,
        )

        record_payments_result.additional_properties = d
        return record_payments_result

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
