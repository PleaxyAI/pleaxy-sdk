from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.purchase_order_matching_change_from import (
    PurchaseOrderMatchingChangeFrom,
    check_purchase_order_matching_change_from,
)
from ..models.purchase_order_matching_change_to import (
    PurchaseOrderMatchingChangeTo,
    check_purchase_order_matching_change_to,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PurchaseOrderMatchingChange")


@_attrs_define
class PurchaseOrderMatchingChange:
    """
    Attributes:
        from_ (PurchaseOrderMatchingChangeFrom | Unset):
        to (PurchaseOrderMatchingChangeTo | Unset):
        reason (str | Unset):
        by (str | Unset):
        by_name (str | Unset):
        at (str | Unset):
    """

    from_: PurchaseOrderMatchingChangeFrom | Unset = UNSET
    to: PurchaseOrderMatchingChangeTo | Unset = UNSET
    reason: str | Unset = UNSET
    by: str | Unset = UNSET
    by_name: str | Unset = UNSET
    at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_: str | Unset = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_

        to: str | Unset = UNSET
        if not isinstance(self.to, Unset):
            to = self.to

        reason = self.reason

        by = self.by

        by_name = self.by_name

        at = self.at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if from_ is not UNSET:
            field_dict["from"] = from_
        if to is not UNSET:
            field_dict["to"] = to
        if reason is not UNSET:
            field_dict["reason"] = reason
        if by is not UNSET:
            field_dict["by"] = by
        if by_name is not UNSET:
            field_dict["byName"] = by_name
        if at is not UNSET:
            field_dict["at"] = at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _from_ = d.pop("from", UNSET)
        from_: PurchaseOrderMatchingChangeFrom | Unset
        if isinstance(_from_, Unset):
            from_ = UNSET
        else:
            from_ = check_purchase_order_matching_change_from(_from_)

        _to = d.pop("to", UNSET)
        to: PurchaseOrderMatchingChangeTo | Unset
        if isinstance(_to, Unset):
            to = UNSET
        else:
            to = check_purchase_order_matching_change_to(_to)

        reason = d.pop("reason", UNSET)

        by = d.pop("by", UNSET)

        by_name = d.pop("byName", UNSET)

        at = d.pop("at", UNSET)

        purchase_order_matching_change = cls(
            from_=from_,
            to=to,
            reason=reason,
            by=by,
            by_name=by_name,
            at=at,
        )

        purchase_order_matching_change.additional_properties = d
        return purchase_order_matching_change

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
