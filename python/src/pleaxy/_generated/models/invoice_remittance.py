from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_remittance_file import InvoiceRemittanceFile


T = TypeVar("T", bound="InvoiceRemittance")


@_attrs_define
class InvoiceRemittance:
    """
    Attributes:
        id (str):
        sent_at (str | Unset):
        sent_by (str | Unset):
        sent_by_name (str | Unset):
        note (str | Unset):
        file (InvoiceRemittanceFile | Unset):
    """

    id: str
    sent_at: str | Unset = UNSET
    sent_by: str | Unset = UNSET
    sent_by_name: str | Unset = UNSET
    note: str | Unset = UNSET
    file: InvoiceRemittanceFile | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        sent_at = self.sent_at

        sent_by = self.sent_by

        sent_by_name = self.sent_by_name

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
        if sent_by is not UNSET:
            field_dict["sentBy"] = sent_by
        if sent_by_name is not UNSET:
            field_dict["sentByName"] = sent_by_name
        if note is not UNSET:
            field_dict["note"] = note
        if file is not UNSET:
            field_dict["file"] = file

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.invoice_remittance_file import InvoiceRemittanceFile

        d = dict(src_dict)
        id = d.pop("id")

        sent_at = d.pop("sentAt", UNSET)

        sent_by = d.pop("sentBy", UNSET)

        sent_by_name = d.pop("sentByName", UNSET)

        note = d.pop("note", UNSET)

        _file = d.pop("file", UNSET)
        file: InvoiceRemittanceFile | Unset
        if isinstance(_file, Unset):
            file = UNSET
        else:
            file = InvoiceRemittanceFile.from_dict(_file)

        invoice_remittance = cls(
            id=id,
            sent_at=sent_at,
            sent_by=sent_by,
            sent_by_name=sent_by_name,
            note=note,
            file=file,
        )

        invoice_remittance.additional_properties = d
        return invoice_remittance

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
