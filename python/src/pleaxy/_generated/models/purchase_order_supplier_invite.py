from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.purchase_order_supplier_invite_status import (
    PurchaseOrderSupplierInviteStatus,
    check_purchase_order_supplier_invite_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PurchaseOrderSupplierInvite")


@_attrs_define
class PurchaseOrderSupplierInvite:
    """
    Attributes:
        status (PurchaseOrderSupplierInviteStatus | Unset):
        connection_id (str | Unset):
        at (str | Unset):
    """

    status: PurchaseOrderSupplierInviteStatus | Unset = UNSET
    connection_id: str | Unset = UNSET
    at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        connection_id = self.connection_id

        at = self.at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if connection_id is not UNSET:
            field_dict["connectionId"] = connection_id
        if at is not UNSET:
            field_dict["at"] = at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: PurchaseOrderSupplierInviteStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_purchase_order_supplier_invite_status(_status)

        connection_id = d.pop("connectionId", UNSET)

        at = d.pop("at", UNSET)

        purchase_order_supplier_invite = cls(
            status=status,
            connection_id=connection_id,
            at=at,
        )

        purchase_order_supplier_invite.additional_properties = d
        return purchase_order_supplier_invite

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
