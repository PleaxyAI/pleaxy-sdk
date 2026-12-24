from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.questionnaire_field_def_doc_type import (
    QuestionnaireFieldDefDocType,
    check_questionnaire_field_def_doc_type,
)
from ..models.questionnaire_field_def_kind import (
    QuestionnaireFieldDefKind,
    check_questionnaire_field_def_kind,
)
from ..models.questionnaire_field_def_type import (
    QuestionnaireFieldDefType,
    check_questionnaire_field_def_type,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.question_condition import QuestionCondition
    from ..models.question_option import QuestionOption


T = TypeVar("T", bound="QuestionnaireFieldDef")


@_attrs_define
class QuestionnaireFieldDef:
    """
    Attributes:
        id (str):
        kind (QuestionnaireFieldDefKind | Unset):
        doc_type (QuestionnaireFieldDefDocType | Unset):
        label (str | Unset):
        required (bool | Unset):
        help_text (str | Unset):
        type_ (QuestionnaireFieldDefType | Unset):
        options (list[QuestionOption] | Unset):
        show_if (QuestionCondition | Unset):
        section (str | Unset):
        flag_if (list[str] | Unset):
    """

    id: str
    kind: QuestionnaireFieldDefKind | Unset = UNSET
    doc_type: QuestionnaireFieldDefDocType | Unset = UNSET
    label: str | Unset = UNSET
    required: bool | Unset = UNSET
    help_text: str | Unset = UNSET
    type_: QuestionnaireFieldDefType | Unset = UNSET
    options: list[QuestionOption] | Unset = UNSET
    show_if: QuestionCondition | Unset = UNSET
    section: str | Unset = UNSET
    flag_if: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        doc_type: str | Unset = UNSET
        if not isinstance(self.doc_type, Unset):
            doc_type = self.doc_type

        label = self.label

        required = self.required

        help_text = self.help_text

        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        options: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.options, Unset):
            options = []
            for options_item_data in self.options:
                options_item = options_item_data.to_dict()
                options.append(options_item)

        show_if: dict[str, Any] | Unset = UNSET
        if not isinstance(self.show_if, Unset):
            show_if = self.show_if.to_dict()

        section = self.section

        flag_if: list[str] | Unset = UNSET
        if not isinstance(self.flag_if, Unset):
            flag_if = self.flag_if

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if kind is not UNSET:
            field_dict["kind"] = kind
        if doc_type is not UNSET:
            field_dict["docType"] = doc_type
        if label is not UNSET:
            field_dict["label"] = label
        if required is not UNSET:
            field_dict["required"] = required
        if help_text is not UNSET:
            field_dict["helpText"] = help_text
        if type_ is not UNSET:
            field_dict["type"] = type_
        if options is not UNSET:
            field_dict["options"] = options
        if show_if is not UNSET:
            field_dict["showIf"] = show_if
        if section is not UNSET:
            field_dict["section"] = section
        if flag_if is not UNSET:
            field_dict["flagIf"] = flag_if

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.question_condition import QuestionCondition
        from ..models.question_option import QuestionOption

        d = dict(src_dict)
        id = d.pop("id")

        _kind = d.pop("kind", UNSET)
        kind: QuestionnaireFieldDefKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_questionnaire_field_def_kind(_kind)

        _doc_type = d.pop("docType", UNSET)
        doc_type: QuestionnaireFieldDefDocType | Unset
        if isinstance(_doc_type, Unset):
            doc_type = UNSET
        else:
            doc_type = check_questionnaire_field_def_doc_type(_doc_type)

        label = d.pop("label", UNSET)

        required = d.pop("required", UNSET)

        help_text = d.pop("helpText", UNSET)

        _type_ = d.pop("type", UNSET)
        type_: QuestionnaireFieldDefType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_questionnaire_field_def_type(_type_)

        _options = d.pop("options", UNSET)
        options: list[QuestionOption] | Unset = UNSET
        if _options is not UNSET:
            options = []
            for options_item_data in _options:
                options_item = QuestionOption.from_dict(options_item_data)

                options.append(options_item)

        _show_if = d.pop("showIf", UNSET)
        show_if: QuestionCondition | Unset
        if isinstance(_show_if, Unset):
            show_if = UNSET
        else:
            show_if = QuestionCondition.from_dict(_show_if)

        section = d.pop("section", UNSET)

        flag_if = cast(list[str], d.pop("flagIf", UNSET))

        questionnaire_field_def = cls(
            id=id,
            kind=kind,
            doc_type=doc_type,
            label=label,
            required=required,
            help_text=help_text,
            type_=type_,
            options=options,
            show_if=show_if,
            section=section,
            flag_if=flag_if,
        )

        questionnaire_field_def.additional_properties = d
        return questionnaire_field_def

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
