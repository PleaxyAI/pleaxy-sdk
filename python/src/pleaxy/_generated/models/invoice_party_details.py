from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.postal_address import PostalAddress


T = TypeVar("T", bound="InvoicePartyDetails")


@_attrs_define
class InvoicePartyDetails:
    """
    Attributes:
        name (str | Unset):
        address_lines (list[str] | Unset):
        address (PostalAddress | Unset):
        tax_id (str | Unset):
        tax_id_label (str | Unset):
    """

    name: str | Unset = UNSET
    address_lines: list[str] | Unset = UNSET
    address: PostalAddress | Unset = UNSET
    tax_id: str | Unset = UNSET
    tax_id_label: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        name = self.name

        address_lines: list[str] | Unset = UNSET
        if not isinstance(self.address_lines, Unset):
            address_lines = self.address_lines

        address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address, Unset):
            address = self.address.to_dict()

        tax_id = self.tax_id

        tax_id_label = self.tax_id_label

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if name is not UNSET:
            field_dict["name"] = name
        if address_lines is not UNSET:
            field_dict["addressLines"] = address_lines
        if address is not UNSET:
            field_dict["address"] = address
        if tax_id is not UNSET:
            field_dict["taxId"] = tax_id
        if tax_id_label is not UNSET:
            field_dict["taxIdLabel"] = tax_id_label

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.postal_address import PostalAddress

        d = dict(src_dict)
        name = d.pop("name", UNSET)

        address_lines = cast(list[str], d.pop("addressLines", UNSET))

        _address = d.pop("address", UNSET)
        address: PostalAddress | Unset
        if isinstance(_address, Unset):
            address = UNSET
        else:
            address = PostalAddress.from_dict(_address)

        tax_id = d.pop("taxId", UNSET)

        tax_id_label = d.pop("taxIdLabel", UNSET)

        invoice_party_details = cls(
            name=name,
            address_lines=address_lines,
            address=address,
            tax_id=tax_id,
            tax_id_label=tax_id_label,
        )

        invoice_party_details.additional_properties = d
        return invoice_party_details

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
