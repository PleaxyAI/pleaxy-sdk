from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.purchase_order_bill_to_source import (
    PurchaseOrderBillToSource,
    check_purchase_order_bill_to_source,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.postal_address import PostalAddress


T = TypeVar("T", bound="PurchaseOrderBillTo")


@_attrs_define
class PurchaseOrderBillTo:
    """
    Attributes:
        source (PurchaseOrderBillToSource | Unset):
        company_name (str | Unset):
        address (PostalAddress | Unset):
        address_text (str | Unset):
        tax_id (str | Unset):
    """

    source: PurchaseOrderBillToSource | Unset = UNSET
    company_name: str | Unset = UNSET
    address: PostalAddress | Unset = UNSET
    address_text: str | Unset = UNSET
    tax_id: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        company_name = self.company_name

        address: dict[str, Any] | Unset = UNSET
        if not isinstance(self.address, Unset):
            address = self.address.to_dict()

        address_text = self.address_text

        tax_id = self.tax_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if source is not UNSET:
            field_dict["source"] = source
        if company_name is not UNSET:
            field_dict["companyName"] = company_name
        if address is not UNSET:
            field_dict["address"] = address
        if address_text is not UNSET:
            field_dict["addressText"] = address_text
        if tax_id is not UNSET:
            field_dict["taxId"] = tax_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.postal_address import PostalAddress

        d = dict(src_dict)
        _source = d.pop("source", UNSET)
        source: PurchaseOrderBillToSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_purchase_order_bill_to_source(_source)

        company_name = d.pop("companyName", UNSET)

        _address = d.pop("address", UNSET)
        address: PostalAddress | Unset
        if isinstance(_address, Unset):
            address = UNSET
        else:
            address = PostalAddress.from_dict(_address)

        address_text = d.pop("addressText", UNSET)

        tax_id = d.pop("taxId", UNSET)

        purchase_order_bill_to = cls(
            source=source,
            company_name=company_name,
            address=address,
            address_text=address_text,
            tax_id=tax_id,
        )

        purchase_order_bill_to.additional_properties = d
        return purchase_order_bill_to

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
