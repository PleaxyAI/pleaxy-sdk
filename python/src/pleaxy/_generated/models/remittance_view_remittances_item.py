from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.remittance_view_remittances_item_file import (
        RemittanceViewRemittancesItemFile,
    )


T = TypeVar("T", bound="RemittanceViewRemittancesItem")


@_attrs_define
class RemittanceViewRemittancesItem:
    """
    Attributes:
        id (str):
        sent_at (str | Unset):
        note (str | Unset):
        file (RemittanceViewRemittancesItemFile | Unset):
    """

    id: str
    sent_at: str | Unset = UNSET
    note: str | Unset = UNSET
    file: RemittanceViewRemittancesItemFile | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        sent_at = self.sent_at

        note = self.note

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
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at
        if note is not UNSET:
            field_dict["note"] = note
        if file is not UNSET:
            field_dict["file"] = file

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.remittance_view_remittances_item_file import (
            RemittanceViewRemittancesItemFile,
        )

        d = dict(src_dict)
        id = d.pop("id")

        sent_at = d.pop("sentAt", UNSET)

        note = d.pop("note", UNSET)

        _file = d.pop("file", UNSET)
        file: RemittanceViewRemittancesItemFile | Unset
        if isinstance(_file, Unset):
            file = UNSET
        else:
            file = RemittanceViewRemittancesItemFile.from_dict(_file)

        remittance_view_remittances_item = cls(
            id=id,
            sent_at=sent_at,
            note=note,
            file=file,
        )

        remittance_view_remittances_item.additional_properties = d
        return remittance_view_remittances_item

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
