from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="AiPurchaseOrderLineRemaining")


@_attrs_define
class AiPurchaseOrderLineRemaining:
    """
    Attributes:
        po_id (str | Unset):
        line_no (float | Unset):
        remaining (float | Unset):
    """

    po_id: str | Unset = UNSET
    line_no: float | Unset = UNSET
    remaining: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        po_id = self.po_id

        line_no = self.line_no

        remaining = self.remaining

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if po_id is not UNSET:
            field_dict["poId"] = po_id
        if line_no is not UNSET:
            field_dict["lineNo"] = line_no
        if remaining is not UNSET:
            field_dict["remaining"] = remaining

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        po_id = d.pop("poId", UNSET)

        line_no = d.pop("lineNo", UNSET)

        remaining = d.pop("remaining", UNSET)

        ai_purchase_order_line_remaining = cls(
            po_id=po_id,
            line_no=line_no,
            remaining=remaining,
        )

        ai_purchase_order_line_remaining.additional_properties = d
        return ai_purchase_order_line_remaining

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
