from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="AutomationRuleConditionInput")


@_attrs_define
class AutomationRuleConditionInput:
    """
    Attributes:
        supplier_workspace_id (str | Unset): The supplier account the rule applies to, as its Workspace ID (e.g.
            `reg_01k5….supplier`).
        supplier_contains (str | Unset): Legacy: supplier-name substring. Matches only documents whose supplier has no
            account; use supplierWorkspaceId for any supplier on Pleaxy.
        max_amount (float | Unset):
    """

    supplier_workspace_id: str | Unset = UNSET
    supplier_contains: str | Unset = UNSET
    max_amount: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        supplier_workspace_id = self.supplier_workspace_id

        supplier_contains = self.supplier_contains

        max_amount = self.max_amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if supplier_workspace_id is not UNSET:
            field_dict["supplierWorkspaceId"] = supplier_workspace_id
        if supplier_contains is not UNSET:
            field_dict["supplierContains"] = supplier_contains
        if max_amount is not UNSET:
            field_dict["maxAmount"] = max_amount

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        supplier_workspace_id = d.pop("supplierWorkspaceId", UNSET)

        supplier_contains = d.pop("supplierContains", UNSET)

        max_amount = d.pop("maxAmount", UNSET)

        automation_rule_condition_input = cls(
            supplier_workspace_id=supplier_workspace_id,
            supplier_contains=supplier_contains,
            max_amount=max_amount,
        )

        automation_rule_condition_input.additional_properties = d
        return automation_rule_condition_input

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
