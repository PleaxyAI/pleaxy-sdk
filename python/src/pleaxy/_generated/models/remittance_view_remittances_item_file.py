from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.remittance_view_remittances_item_file_content_type import (
    RemittanceViewRemittancesItemFileContentType,
    check_remittance_view_remittances_item_file_content_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="RemittanceViewRemittancesItemFile")


@_attrs_define
class RemittanceViewRemittancesItemFile:
    """
    Attributes:
        file_name (str | Unset):
        content_type (RemittanceViewRemittancesItemFileContentType | Unset):
        size_bytes (float | Unset):
    """

    file_name: str | Unset = UNSET
    content_type: RemittanceViewRemittancesItemFileContentType | Unset = UNSET
    size_bytes: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        file_name = self.file_name

        content_type: str | Unset = UNSET
        if not isinstance(self.content_type, Unset):
            content_type = self.content_type

        size_bytes = self.size_bytes

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if file_name is not UNSET:
            field_dict["fileName"] = file_name
        if content_type is not UNSET:
            field_dict["contentType"] = content_type
        if size_bytes is not UNSET:
            field_dict["sizeBytes"] = size_bytes

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        file_name = d.pop("fileName", UNSET)

        _content_type = d.pop("contentType", UNSET)
        content_type: RemittanceViewRemittancesItemFileContentType | Unset
        if isinstance(_content_type, Unset):
            content_type = UNSET
        else:
            content_type = check_remittance_view_remittances_item_file_content_type(
                _content_type
            )

        size_bytes = d.pop("sizeBytes", UNSET)

        remittance_view_remittances_item_file = cls(
            file_name=file_name,
            content_type=content_type,
            size_bytes=size_bytes,
        )

        remittance_view_remittances_item_file.additional_properties = d
        return remittance_view_remittances_item_file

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
