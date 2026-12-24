from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.purchase_order_punchout_claimed import PurchaseOrderPunchoutClaimed


T = TypeVar("T", bound="PurchaseOrderPunchout")


@_attrs_define
class PurchaseOrderPunchout:
    """
    Attributes:
        claimed (PurchaseOrderPunchoutClaimed | Unset):
    """

    claimed: PurchaseOrderPunchoutClaimed | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        claimed: dict[str, Any] | Unset = UNSET
        if not isinstance(self.claimed, Unset):
            claimed = self.claimed.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if claimed is not UNSET:
            field_dict["claimed"] = claimed

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.purchase_order_punchout_claimed import (
            PurchaseOrderPunchoutClaimed,
        )

        d = dict(src_dict)
        _claimed = d.pop("claimed", UNSET)
        claimed: PurchaseOrderPunchoutClaimed | Unset
        if isinstance(_claimed, Unset):
            claimed = UNSET
        else:
            claimed = PurchaseOrderPunchoutClaimed.from_dict(_claimed)

        purchase_order_punchout = cls(
            claimed=claimed,
        )

        purchase_order_punchout.additional_properties = d
        return purchase_order_punchout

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
