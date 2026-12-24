from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.questionnaire_response_item_status import (
    QuestionnaireResponseItemStatus,
    check_questionnaire_response_item_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.questionnaire_file_answer import QuestionnaireFileAnswer


T = TypeVar("T", bound="QuestionnaireResponseItem")


@_attrs_define
class QuestionnaireResponseItem:
    """
    Attributes:
        field_id (str | Unset):
        status (QuestionnaireResponseItemStatus | Unset):
        supplier_document_id (str | Unset):
        text_answer (str | Unset):
        selected_option_ids (list[str] | Unset):
        file (QuestionnaireFileAnswer | Unset):
        flagged (bool | Unset):
    """

    field_id: str | Unset = UNSET
    status: QuestionnaireResponseItemStatus | Unset = UNSET
    supplier_document_id: str | Unset = UNSET
    text_answer: str | Unset = UNSET
    selected_option_ids: list[str] | Unset = UNSET
    file: QuestionnaireFileAnswer | Unset = UNSET
    flagged: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        field_id = self.field_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        supplier_document_id = self.supplier_document_id

        text_answer = self.text_answer

        selected_option_ids: list[str] | Unset = UNSET
        if not isinstance(self.selected_option_ids, Unset):
            selected_option_ids = self.selected_option_ids

        file: dict[str, Any] | Unset = UNSET
        if not isinstance(self.file, Unset):
            file = self.file.to_dict()

        flagged = self.flagged

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if field_id is not UNSET:
            field_dict["fieldId"] = field_id
        if status is not UNSET:
            field_dict["status"] = status
        if supplier_document_id is not UNSET:
            field_dict["supplierDocumentId"] = supplier_document_id
        if text_answer is not UNSET:
            field_dict["textAnswer"] = text_answer
        if selected_option_ids is not UNSET:
            field_dict["selectedOptionIds"] = selected_option_ids
        if file is not UNSET:
            field_dict["file"] = file
        if flagged is not UNSET:
            field_dict["flagged"] = flagged

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.questionnaire_file_answer import QuestionnaireFileAnswer

        d = dict(src_dict)
        field_id = d.pop("fieldId", UNSET)

        _status = d.pop("status", UNSET)
        status: QuestionnaireResponseItemStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_questionnaire_response_item_status(_status)

        supplier_document_id = d.pop("supplierDocumentId", UNSET)

        text_answer = d.pop("textAnswer", UNSET)

        selected_option_ids = cast(list[str], d.pop("selectedOptionIds", UNSET))

        _file = d.pop("file", UNSET)
        file: QuestionnaireFileAnswer | Unset
        if isinstance(_file, Unset):
            file = UNSET
        else:
            file = QuestionnaireFileAnswer.from_dict(_file)

        flagged = d.pop("flagged", UNSET)

        questionnaire_response_item = cls(
            field_id=field_id,
            status=status,
            supplier_document_id=supplier_document_id,
            text_answer=text_answer,
            selected_option_ids=selected_option_ids,
            file=file,
            flagged=flagged,
        )

        questionnaire_response_item.additional_properties = d
        return questionnaire_response_item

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
