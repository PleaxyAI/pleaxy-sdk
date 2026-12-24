from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sourcing_comparison_field import SourcingComparisonField


T = TypeVar("T", bound="SourcingComparisonQuestionnaire")


@_attrs_define
class SourcingComparisonQuestionnaire:
    """
    Attributes:
        template_id (str | Unset):
        version (float | Unset):
        name (str | Unset):
        fields (list[SourcingComparisonField] | Unset):
    """

    template_id: str | Unset = UNSET
    version: float | Unset = UNSET
    name: str | Unset = UNSET
    fields: list[SourcingComparisonField] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        template_id = self.template_id

        version = self.version

        name = self.name

        fields: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = []
            for fields_item_data in self.fields:
                fields_item = fields_item_data.to_dict()
                fields.append(fields_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if template_id is not UNSET:
            field_dict["templateId"] = template_id
        if version is not UNSET:
            field_dict["version"] = version
        if name is not UNSET:
            field_dict["name"] = name
        if fields is not UNSET:
            field_dict["fields"] = fields

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sourcing_comparison_field import SourcingComparisonField

        d = dict(src_dict)
        template_id = d.pop("templateId", UNSET)

        version = d.pop("version", UNSET)

        name = d.pop("name", UNSET)

        _fields = d.pop("fields", UNSET)
        fields: list[SourcingComparisonField] | Unset = UNSET
        if _fields is not UNSET:
            fields = []
            for fields_item_data in _fields:
                fields_item = SourcingComparisonField.from_dict(fields_item_data)

                fields.append(fields_item)

        sourcing_comparison_questionnaire = cls(
            template_id=template_id,
            version=version,
            name=name,
            fields=fields,
        )

        sourcing_comparison_questionnaire.additional_properties = d
        return sourcing_comparison_questionnaire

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
