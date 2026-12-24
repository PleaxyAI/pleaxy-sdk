from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.focus_export_format import FocusExportFormat, check_focus_export_format
from ..models.focus_export_include import FocusExportInclude, check_focus_export_include
from ..models.focus_export_status import FocusExportStatus, check_focus_export_status
from ..models.focus_export_version import FocusExportVersion, check_focus_export_version
from ..types import UNSET, Unset

T = TypeVar("T", bound="FocusExport")


@_attrs_define
class FocusExport:
    """
    Attributes:
        id (str):
        status (FocusExportStatus | Unset):
        created_at (str | Unset):
        version (FocusExportVersion | Unset):
        include (FocusExportInclude | Unset):
        from_ (str | Unset):
        to (str | Unset):
        format_ (FocusExportFormat | Unset):
        row_count (float | Unset):
        document_count (float | Unset):
        expires_at (str | Unset):
        commitment_count (float | Unset):
        download_url (str | Unset):
        metadata_url (str | Unset):
        commitments_url (str | Unset):
    """

    id: str
    status: FocusExportStatus | Unset = UNSET
    created_at: str | Unset = UNSET
    version: FocusExportVersion | Unset = UNSET
    include: FocusExportInclude | Unset = UNSET
    from_: str | Unset = UNSET
    to: str | Unset = UNSET
    format_: FocusExportFormat | Unset = UNSET
    row_count: float | Unset = UNSET
    document_count: float | Unset = UNSET
    expires_at: str | Unset = UNSET
    commitment_count: float | Unset = UNSET
    download_url: str | Unset = UNSET
    metadata_url: str | Unset = UNSET
    commitments_url: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        created_at = self.created_at

        version: str | Unset = UNSET
        if not isinstance(self.version, Unset):
            version = self.version

        include: str | Unset = UNSET
        if not isinstance(self.include, Unset):
            include = self.include

        from_ = self.from_

        to = self.to

        format_: str | Unset = UNSET
        if not isinstance(self.format_, Unset):
            format_ = self.format_

        row_count = self.row_count

        document_count = self.document_count

        expires_at = self.expires_at

        commitment_count = self.commitment_count

        download_url = self.download_url

        metadata_url = self.metadata_url

        commitments_url = self.commitments_url

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if status is not UNSET:
            field_dict["status"] = status
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if version is not UNSET:
            field_dict["version"] = version
        if include is not UNSET:
            field_dict["include"] = include
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if format_ is not UNSET:
            field_dict["format"] = format_
        if row_count is not UNSET:
            field_dict["rowCount"] = row_count
        if document_count is not UNSET:
            field_dict["documentCount"] = document_count
        if expires_at is not UNSET:
            field_dict["expiresAt"] = expires_at
        if commitment_count is not UNSET:
            field_dict["commitmentCount"] = commitment_count
        if download_url is not UNSET:
            field_dict["downloadUrl"] = download_url
        if metadata_url is not UNSET:
            field_dict["metadataUrl"] = metadata_url
        if commitments_url is not UNSET:
            field_dict["commitmentsUrl"] = commitments_url

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        id = d.pop("id")

        _status = d.pop("status", UNSET)
        status: FocusExportStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_focus_export_status(_status)

        created_at = d.pop("createdAt", UNSET)

        _version = d.pop("version", UNSET)
        version: FocusExportVersion | Unset
        if isinstance(_version, Unset):
            version = UNSET
        else:
            version = check_focus_export_version(_version)

        _include = d.pop("include", UNSET)
        include: FocusExportInclude | Unset
        if isinstance(_include, Unset):
            include = UNSET
        else:
            include = check_focus_export_include(_include)

        from_ = d.pop("from", UNSET)

        to = d.pop("to", UNSET)

        _format_ = d.pop("format", UNSET)
        format_: FocusExportFormat | Unset
        if isinstance(_format_, Unset):
            format_ = UNSET
        else:
            format_ = check_focus_export_format(_format_)

        row_count = d.pop("rowCount", UNSET)

        document_count = d.pop("documentCount", UNSET)

        expires_at = d.pop("expiresAt", UNSET)

        commitment_count = d.pop("commitmentCount", UNSET)

        download_url = d.pop("downloadUrl", UNSET)

        metadata_url = d.pop("metadataUrl", UNSET)

        commitments_url = d.pop("commitmentsUrl", UNSET)

        focus_export = cls(
            id=id,
            status=status,
            created_at=created_at,
            version=version,
            include=include,
            from_=from_,
            to=to,
            format_=format_,
            row_count=row_count,
            document_count=document_count,
            expires_at=expires_at,
            commitment_count=commitment_count,
            download_url=download_url,
            metadata_url=metadata_url,
            commitments_url=commitments_url,
        )

        focus_export.additional_properties = d
        return focus_export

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
