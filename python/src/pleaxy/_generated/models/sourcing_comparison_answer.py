from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="SourcingComparisonAnswer")


@_attrs_define
class SourcingComparisonAnswer:
    """
    Attributes:
        supplier_key (str | Unset):
        asked (bool | Unset):
        file_name (str | Unset):
        points (float | None | Unset):
        flagged (bool | Unset):
        file_id (str | Unset):
        text_answer (str | Unset):
        selected_option_ids (list[str] | Unset):
    """

    supplier_key: str | Unset = UNSET
    asked: bool | Unset = UNSET
    file_name: str | Unset = UNSET
    points: float | None | Unset = UNSET
    flagged: bool | Unset = UNSET
    file_id: str | Unset = UNSET
    text_answer: str | Unset = UNSET
    selected_option_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        supplier_key = self.supplier_key

        asked = self.asked

        file_name = self.file_name

        points: float | None | Unset
        if isinstance(self.points, Unset):
            points = UNSET
        else:
            points = self.points

        flagged = self.flagged

        file_id = self.file_id

        text_answer = self.text_answer

        selected_option_ids: list[str] | Unset = UNSET
        if not isinstance(self.selected_option_ids, Unset):
            selected_option_ids = self.selected_option_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if supplier_key is not UNSET:
            field_dict["supplierKey"] = supplier_key
        if asked is not UNSET:
            field_dict["asked"] = asked
        if file_name is not UNSET:
            field_dict["fileName"] = file_name
        if points is not UNSET:
            field_dict["points"] = points
        if flagged is not UNSET:
            field_dict["flagged"] = flagged
        if file_id is not UNSET:
            field_dict["fileId"] = file_id
        if text_answer is not UNSET:
            field_dict["textAnswer"] = text_answer
        if selected_option_ids is not UNSET:
            field_dict["selectedOptionIds"] = selected_option_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        supplier_key = d.pop("supplierKey", UNSET)

        asked = d.pop("asked", UNSET)

        file_name = d.pop("fileName", UNSET)

        def _parse_points(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        points = _parse_points(d.pop("points", UNSET))

        flagged = d.pop("flagged", UNSET)

        file_id = d.pop("fileId", UNSET)

        text_answer = d.pop("textAnswer", UNSET)

        selected_option_ids = cast(list[str], d.pop("selectedOptionIds", UNSET))

        sourcing_comparison_answer = cls(
            supplier_key=supplier_key,
            asked=asked,
            file_name=file_name,
            points=points,
            flagged=flagged,
            file_id=file_id,
            text_answer=text_answer,
            selected_option_ids=selected_option_ids,
        )

        sourcing_comparison_answer.additional_properties = d
        return sourcing_comparison_answer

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
