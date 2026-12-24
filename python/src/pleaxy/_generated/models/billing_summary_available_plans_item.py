from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.billing_summary_available_plans_item_plan import (
    BillingSummaryAvailablePlansItemPlan,
    check_billing_summary_available_plans_item_plan,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.price_amount import PriceAmount
    from ..models.region_tier_price import RegionTierPrice


T = TypeVar("T", bound="BillingSummaryAvailablePlansItem")


@_attrs_define
class BillingSummaryAvailablePlansItem:
    """
    Attributes:
        plan (BillingSummaryAvailablePlansItemPlan | Unset):
        monthly_price_label (str | Unset):
        monthly_price (PriceAmount | Unset):
        yearly_price_label (str | Unset):
        yearly_price (PriceAmount | Unset):
        additional_region_price_labels (list[str] | Unset):
        additional_region_prices (list[RegionTierPrice] | Unset):
    """

    plan: BillingSummaryAvailablePlansItemPlan | Unset = UNSET
    monthly_price_label: str | Unset = UNSET
    monthly_price: PriceAmount | Unset = UNSET
    yearly_price_label: str | Unset = UNSET
    yearly_price: PriceAmount | Unset = UNSET
    additional_region_price_labels: list[str] | Unset = UNSET
    additional_region_prices: list[RegionTierPrice] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        plan: str | Unset = UNSET
        if not isinstance(self.plan, Unset):
            plan = self.plan

        monthly_price_label = self.monthly_price_label

        monthly_price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.monthly_price, Unset):
            monthly_price = self.monthly_price.to_dict()

        yearly_price_label = self.yearly_price_label

        yearly_price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.yearly_price, Unset):
            yearly_price = self.yearly_price.to_dict()

        additional_region_price_labels: list[str] | Unset = UNSET
        if not isinstance(self.additional_region_price_labels, Unset):
            additional_region_price_labels = self.additional_region_price_labels

        additional_region_prices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.additional_region_prices, Unset):
            additional_region_prices = []
            for additional_region_prices_item_data in self.additional_region_prices:
                additional_region_prices_item = (
                    additional_region_prices_item_data.to_dict()
                )
                additional_region_prices.append(additional_region_prices_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if plan is not UNSET:
            field_dict["plan"] = plan
        if monthly_price_label is not UNSET:
            field_dict["monthlyPriceLabel"] = monthly_price_label
        if monthly_price is not UNSET:
            field_dict["monthlyPrice"] = monthly_price
        if yearly_price_label is not UNSET:
            field_dict["yearlyPriceLabel"] = yearly_price_label
        if yearly_price is not UNSET:
            field_dict["yearlyPrice"] = yearly_price
        if additional_region_price_labels is not UNSET:
            field_dict["additionalRegionPriceLabels"] = additional_region_price_labels
        if additional_region_prices is not UNSET:
            field_dict["additionalRegionPrices"] = additional_region_prices

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.price_amount import PriceAmount
        from ..models.region_tier_price import RegionTierPrice

        d = dict(src_dict)
        _plan = d.pop("plan", UNSET)
        plan: BillingSummaryAvailablePlansItemPlan | Unset
        if isinstance(_plan, Unset):
            plan = UNSET
        else:
            plan = check_billing_summary_available_plans_item_plan(_plan)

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

        additional_region_price_labels = cast(
            list[str], d.pop("additionalRegionPriceLabels", UNSET)
        )

        _additional_region_prices = d.pop("additionalRegionPrices", UNSET)
        additional_region_prices: list[RegionTierPrice] | Unset = UNSET
        if _additional_region_prices is not UNSET:
            additional_region_prices = []
            for additional_region_prices_item_data in _additional_region_prices:
                additional_region_prices_item = RegionTierPrice.from_dict(
                    additional_region_prices_item_data
                )

                additional_region_prices.append(additional_region_prices_item)

        billing_summary_available_plans_item = cls(
            plan=plan,
            monthly_price_label=monthly_price_label,
            monthly_price=monthly_price,
            yearly_price_label=yearly_price_label,
            yearly_price=yearly_price,
            additional_region_price_labels=additional_region_price_labels,
            additional_region_prices=additional_region_prices,
        )

        billing_summary_available_plans_item.additional_properties = d
        return billing_summary_available_plans_item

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
