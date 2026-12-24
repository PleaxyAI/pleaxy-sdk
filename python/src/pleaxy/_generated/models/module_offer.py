from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.module_offer_item import ModuleOfferItem, check_module_offer_item
from ..models.module_offer_kind import ModuleOfferKind, check_module_offer_kind
from ..models.module_offer_modules_item import (
    ModuleOfferModulesItem,
    check_module_offer_modules_item,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.price_amount import PriceAmount


T = TypeVar("T", bound="ModuleOffer")


@_attrs_define
class ModuleOffer:
    """
    Attributes:
        item (ModuleOfferItem | Unset):
        kind (ModuleOfferKind | Unset):
        modules (list[ModuleOfferModulesItem] | Unset):
        monthly_price_label (str | Unset):
        monthly_price (PriceAmount | Unset):
        yearly_price_label (str | Unset):
        yearly_price (PriceAmount | Unset):
    """

    item: ModuleOfferItem | Unset = UNSET
    kind: ModuleOfferKind | Unset = UNSET
    modules: list[ModuleOfferModulesItem] | Unset = UNSET
    monthly_price_label: str | Unset = UNSET
    monthly_price: PriceAmount | Unset = UNSET
    yearly_price_label: str | Unset = UNSET
    yearly_price: PriceAmount | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        item: str | Unset = UNSET
        if not isinstance(self.item, Unset):
            item = self.item

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        modules: list[str] | Unset = UNSET
        if not isinstance(self.modules, Unset):
            modules = []
            for modules_item_data in self.modules:
                modules_item: str = modules_item_data
                modules.append(modules_item)

        monthly_price_label = self.monthly_price_label

        monthly_price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.monthly_price, Unset):
            monthly_price = self.monthly_price.to_dict()

        yearly_price_label = self.yearly_price_label

        yearly_price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.yearly_price, Unset):
            yearly_price = self.yearly_price.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if item is not UNSET:
            field_dict["item"] = item
        if kind is not UNSET:
            field_dict["kind"] = kind
        if modules is not UNSET:
            field_dict["modules"] = modules
        if monthly_price_label is not UNSET:
            field_dict["monthlyPriceLabel"] = monthly_price_label
        if monthly_price is not UNSET:
            field_dict["monthlyPrice"] = monthly_price
        if yearly_price_label is not UNSET:
            field_dict["yearlyPriceLabel"] = yearly_price_label
        if yearly_price is not UNSET:
            field_dict["yearlyPrice"] = yearly_price

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.price_amount import PriceAmount

        d = dict(src_dict)
        _item = d.pop("item", UNSET)
        item: ModuleOfferItem | Unset
        if isinstance(_item, Unset):
            item = UNSET
        else:
            item = check_module_offer_item(_item)

        _kind = d.pop("kind", UNSET)
        kind: ModuleOfferKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_module_offer_kind(_kind)

        _modules = d.pop("modules", UNSET)
        modules: list[ModuleOfferModulesItem] | Unset = UNSET
        if _modules is not UNSET:
            modules = []
            for modules_item_data in _modules:
                modules_item = check_module_offer_modules_item(modules_item_data)

                modules.append(modules_item)

        monthly_price_label = d.pop("monthlyPriceLabel", UNSET)

        _monthly_price = d.pop("monthlyPrice", UNSET)
        monthly_price: PriceAmount | Unset
        if isinstance(_monthly_price, Unset):
            monthly_price = UNSET
        else:
            monthly_price = PriceAmount.from_dict(_monthly_price)

        yearly_price_label = d.pop("yearlyPriceLabel", UNSET)

        _yearly_price = d.pop("yearlyPrice", UNSET)
        yearly_price: PriceAmount | Unset
        if isinstance(_yearly_price, Unset):
            yearly_price = UNSET
        else:
            yearly_price = PriceAmount.from_dict(_yearly_price)

        module_offer = cls(
            item=item,
            kind=kind,
            modules=modules,
            monthly_price_label=monthly_price_label,
            monthly_price=monthly_price,
            yearly_price_label=yearly_price_label,
            yearly_price=yearly_price,
        )

        module_offer.additional_properties = d
        return module_offer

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
