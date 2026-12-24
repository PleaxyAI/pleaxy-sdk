from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.billing_summary_pending_module_removal_modules_item import (
    BillingSummaryPendingModuleRemovalModulesItem,
    check_billing_summary_pending_module_removal_modules_item,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="BillingSummaryPendingModuleRemoval")


@_attrs_define
class BillingSummaryPendingModuleRemoval:
    """
    Attributes:
        modules (list[BillingSummaryPendingModuleRemovalModulesItem] | Unset):
        at (str | Unset):
    """

    modules: list[BillingSummaryPendingModuleRemovalModulesItem] | Unset = UNSET
    at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        modules: list[str] | Unset = UNSET
        if not isinstance(self.modules, Unset):
            modules = []
            for modules_item_data in self.modules:
                modules_item: str = modules_item_data
                modules.append(modules_item)

        at = self.at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if modules is not UNSET:
            field_dict["modules"] = modules
        if at is not UNSET:
            field_dict["at"] = at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _modules = d.pop("modules", UNSET)
        modules: list[BillingSummaryPendingModuleRemovalModulesItem] | Unset = UNSET
        if _modules is not UNSET:
            modules = []
            for modules_item_data in _modules:
                modules_item = (
                    check_billing_summary_pending_module_removal_modules_item(
                        modules_item_data
                    )
                )

                modules.append(modules_item)

        at = d.pop("at", UNSET)

        billing_summary_pending_module_removal = cls(
            modules=modules,
            at=at,
        )

        billing_summary_pending_module_removal.additional_properties = d
        return billing_summary_pending_module_removal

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
