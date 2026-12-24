from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.contract_document_content_type import (
    ContractDocumentContentType,
    check_contract_document_content_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractDocument")


@_attrs_define
class ContractDocument:
    """
    Attributes:
        import_id (str | Unset):
        file_name (str | Unset):
        content_type (ContractDocumentContentType | Unset):
        version (float | Unset):
        added_at (str | Unset):
        sha256 (str | Unset):
    """

    import_id: str | Unset = UNSET
    file_name: str | Unset = UNSET
    content_type: ContractDocumentContentType | Unset = UNSET
    version: float | Unset = UNSET
    added_at: str | Unset = UNSET
    sha256: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        import_id = self.import_id

        file_name = self.file_name

        content_type: str | Unset = UNSET
        if not isinstance(self.content_type, Unset):
            content_type = self.content_type

        version = self.version

        added_at = self.added_at

        sha256 = self.sha256

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if import_id is not UNSET:
            field_dict["importId"] = import_id
        if file_name is not UNSET:
            field_dict["fileName"] = file_name
        if content_type is not UNSET:
            field_dict["contentType"] = content_type
        if version is not UNSET:
            field_dict["version"] = version
        if added_at is not UNSET:
            field_dict["addedAt"] = added_at
        if sha256 is not UNSET:
            field_dict["sha256"] = sha256

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        import_id = d.pop("importId", UNSET)

        file_name = d.pop("fileName", UNSET)

        _content_type = d.pop("contentType", UNSET)
        content_type: ContractDocumentContentType | Unset
        if isinstance(_content_type, Unset):
            content_type = UNSET
        else:
            content_type = check_contract_document_content_type(_content_type)

        version = d.pop("version", UNSET)

        added_at = d.pop("addedAt", UNSET)

        sha256 = d.pop("sha256", UNSET)

        contract_document = cls(
            import_id=import_id,
            file_name=file_name,
            content_type=content_type,
            version=version,
            added_at=added_at,
            sha256=sha256,
        )

        contract_document.additional_properties = d
        return contract_document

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
