from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.reconciliation_result_checked_item_group import (
    ReconciliationResultCheckedItemGroup,
    check_reconciliation_result_checked_item_group,
)
from ..models.reconciliation_result_checked_item_result import (
    ReconciliationResultCheckedItemResult,
    check_reconciliation_result_checked_item_result,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ReconciliationResultCheckedItem")


@_attrs_define
class ReconciliationResultCheckedItem:
    """
    Attributes:
        group (ReconciliationResultCheckedItemGroup | Unset):
        result (ReconciliationResultCheckedItemResult | Unset):
    """

    group: ReconciliationResultCheckedItemGroup | Unset = UNSET
    result: ReconciliationResultCheckedItemResult | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        group: str | Unset = UNSET
        if not isinstance(self.group, Unset):
            group = self.group

        result: str | Unset = UNSET
        if not isinstance(self.result, Unset):
            result = self.result

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if group is not UNSET:
            field_dict["group"] = group
        if result is not UNSET:
            field_dict["result"] = result

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _group = d.pop("group", UNSET)
        group: ReconciliationResultCheckedItemGroup | Unset
        if isinstance(_group, Unset):
            group = UNSET
        else:
            group = check_reconciliation_result_checked_item_group(_group)

        _result = d.pop("result", UNSET)
        result: ReconciliationResultCheckedItemResult | Unset
        if isinstance(_result, Unset):
            result = UNSET
        else:
            result = check_reconciliation_result_checked_item_result(_result)

        reconciliation_result_checked_item = cls(
            group=group,
            result=result,
        )

        reconciliation_result_checked_item.additional_properties = d
        return reconciliation_result_checked_item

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
