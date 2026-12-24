from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.supplier_remittance_view_file import SupplierRemittanceViewFile


T = TypeVar("T", bound="SupplierRemittanceView")


@_attrs_define
class SupplierRemittanceView:
    """
    Attributes:
        id (str):
        note (str | Unset):
        sent_at (str | Unset):
        file (SupplierRemittanceViewFile | Unset):
    """

    id: str
    note: str | Unset = UNSET
    sent_at: str | Unset = UNSET
    file: SupplierRemittanceViewFile | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        note = self.note

        sent_at = self.sent_at

        file: dict[str, Any] | Unset = UNSET
        if not isinstance(self.file, Unset):
            file = self.file.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if note is not UNSET:
            field_dict["note"] = note
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at
        if file is not UNSET:
            field_dict["file"] = file

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.supplier_remittance_view_file import SupplierRemittanceViewFile

        d = dict(src_dict)
        id = d.pop("id")

        note = d.pop("note", UNSET)

        sent_at = d.pop("sentAt", UNSET)

        _file = d.pop("file", UNSET)
        file: SupplierRemittanceViewFile | Unset
        if isinstance(_file, Unset):
            file = UNSET
        else:
            file = SupplierRemittanceViewFile.from_dict(_file)

        supplier_remittance_view = cls(
            id=id,
            note=note,
            sent_at=sent_at,
            file=file,
        )

        supplier_remittance_view.additional_properties = d
        return supplier_remittance_view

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
