from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.billing_summary_interval import (
    BillingSummaryInterval,
    check_billing_summary_interval,
)
from ..models.billing_summary_managed_by import (
    BillingSummaryManagedBy,
    check_billing_summary_managed_by,
)
from ..models.billing_summary_modules_item import (
    BillingSummaryModulesItem,
    check_billing_summary_modules_item,
)
from ..models.billing_summary_plan import BillingSummaryPlan, check_billing_summary_plan
from ..models.billing_summary_subscription_status import (
    BillingSummarySubscriptionStatus,
    check_billing_summary_subscription_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.billing_summary_available_plans_item import (
        BillingSummaryAvailablePlansItem,
    )
    from ..models.billing_summary_aws_marketplace import BillingSummaryAwsMarketplace
    from ..models.billing_summary_pending_module_removal import (
        BillingSummaryPendingModuleRemoval,
    )
    from ..models.module_offer import ModuleOffer
    from ..models.price_amount import PriceAmount


T = TypeVar("T", bound="BillingSummary")


@_attrs_define
class BillingSummary:
    """
    Attributes:
        billing_enabled (bool | Unset):
        plan (BillingSummaryPlan | Unset):
        managed_by (BillingSummaryManagedBy | Unset):
        aws_marketplace (BillingSummaryAwsMarketplace | Unset):
        has_billing_account (bool | Unset):
        subscription_status (BillingSummarySubscriptionStatus | Unset):
        current_period_end (str | Unset):
        cancel_at_period_end (bool | Unset):
        past_due_since (str | Unset):
        buyer_region_count (float | Unset):
        supplier_region_count (float | Unset):
        interval (BillingSummaryInterval | Unset):
        available_plans (list[BillingSummaryAvailablePlansItem] | Unset):
        current_price_label (str | Unset):
        current_price (PriceAmount | Unset):
        current_total_label (str | Unset):
        current_total (PriceAmount | Unset):
        modules (list[BillingSummaryModulesItem] | Unset):
        module_offers (list[ModuleOffer] | Unset):
        pending_module_removal (BillingSummaryPendingModuleRemoval | Unset):
    """

    billing_enabled: bool | Unset = UNSET
    plan: BillingSummaryPlan | Unset = UNSET
    managed_by: BillingSummaryManagedBy | Unset = UNSET
    aws_marketplace: BillingSummaryAwsMarketplace | Unset = UNSET
    has_billing_account: bool | Unset = UNSET
    subscription_status: BillingSummarySubscriptionStatus | Unset = UNSET
    current_period_end: str | Unset = UNSET
    cancel_at_period_end: bool | Unset = UNSET
    past_due_since: str | Unset = UNSET
    buyer_region_count: float | Unset = UNSET
    supplier_region_count: float | Unset = UNSET
    interval: BillingSummaryInterval | Unset = UNSET
    available_plans: list[BillingSummaryAvailablePlansItem] | Unset = UNSET
    current_price_label: str | Unset = UNSET
    current_price: PriceAmount | Unset = UNSET
    current_total_label: str | Unset = UNSET
    current_total: PriceAmount | Unset = UNSET
    modules: list[BillingSummaryModulesItem] | Unset = UNSET
    module_offers: list[ModuleOffer] | Unset = UNSET
    pending_module_removal: BillingSummaryPendingModuleRemoval | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        billing_enabled = self.billing_enabled

        plan: str | Unset = UNSET
        if not isinstance(self.plan, Unset):
            plan = self.plan

        managed_by: str | Unset = UNSET
        if not isinstance(self.managed_by, Unset):
            managed_by = self.managed_by

        aws_marketplace: dict[str, Any] | Unset = UNSET
        if not isinstance(self.aws_marketplace, Unset):
            aws_marketplace = self.aws_marketplace.to_dict()

        has_billing_account = self.has_billing_account

        subscription_status: str | Unset = UNSET
        if not isinstance(self.subscription_status, Unset):
            subscription_status = self.subscription_status

        current_period_end = self.current_period_end

        cancel_at_period_end = self.cancel_at_period_end

        past_due_since = self.past_due_since

        buyer_region_count = self.buyer_region_count

        supplier_region_count = self.supplier_region_count

        interval: str | Unset = UNSET
        if not isinstance(self.interval, Unset):
            interval = self.interval

        available_plans: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.available_plans, Unset):
            available_plans = []
            for available_plans_item_data in self.available_plans:
                available_plans_item = available_plans_item_data.to_dict()
                available_plans.append(available_plans_item)

        current_price_label = self.current_price_label

        current_price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.current_price, Unset):
            current_price = self.current_price.to_dict()

        current_total_label = self.current_total_label

        current_total: dict[str, Any] | Unset = UNSET
        if not isinstance(self.current_total, Unset):
            current_total = self.current_total.to_dict()

        modules: list[str] | Unset = UNSET
        if not isinstance(self.modules, Unset):
            modules = []
            for modules_item_data in self.modules:
                modules_item: str = modules_item_data
                modules.append(modules_item)

        module_offers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.module_offers, Unset):
            module_offers = []
            for module_offers_item_data in self.module_offers:
                module_offers_item = module_offers_item_data.to_dict()
                module_offers.append(module_offers_item)

        pending_module_removal: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pending_module_removal, Unset):
            pending_module_removal = self.pending_module_removal.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if billing_enabled is not UNSET:
            field_dict["billingEnabled"] = billing_enabled
        if plan is not UNSET:
            field_dict["plan"] = plan
        if managed_by is not UNSET:
            field_dict["managedBy"] = managed_by
        if aws_marketplace is not UNSET:
            field_dict["awsMarketplace"] = aws_marketplace
        if has_billing_account is not UNSET:
            field_dict["hasBillingAccount"] = has_billing_account
        if subscription_status is not UNSET:
            field_dict["subscriptionStatus"] = subscription_status
        if current_period_end is not UNSET:
            field_dict["currentPeriodEnd"] = current_period_end
        if cancel_at_period_end is not UNSET:
            field_dict["cancelAtPeriodEnd"] = cancel_at_period_end
        if past_due_since is not UNSET:
            field_dict["pastDueSince"] = past_due_since
        if buyer_region_count is not UNSET:
            field_dict["buyerRegionCount"] = buyer_region_count
        if supplier_region_count is not UNSET:
            field_dict["supplierRegionCount"] = supplier_region_count
        if interval is not UNSET:
            field_dict["interval"] = interval
        if available_plans is not UNSET:
            field_dict["availablePlans"] = available_plans
        if current_price_label is not UNSET:
            field_dict["currentPriceLabel"] = current_price_label
        if current_price is not UNSET:
            field_dict["currentPrice"] = current_price
        if current_total_label is not UNSET:
            field_dict["currentTotalLabel"] = current_total_label
        if current_total is not UNSET:
            field_dict["currentTotal"] = current_total
        if modules is not UNSET:
            field_dict["modules"] = modules
        if module_offers is not UNSET:
            field_dict["moduleOffers"] = module_offers
        if pending_module_removal is not UNSET:
            field_dict["pendingModuleRemoval"] = pending_module_removal

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.billing_summary_available_plans_item import (
            BillingSummaryAvailablePlansItem,
        )
        from ..models.billing_summary_aws_marketplace import (
            BillingSummaryAwsMarketplace,
        )
        from ..models.billing_summary_pending_module_removal import (
            BillingSummaryPendingModuleRemoval,
        )
        from ..models.module_offer import ModuleOffer
        from ..models.price_amount import PriceAmount

        d = dict(src_dict)
        billing_enabled = d.pop("billingEnabled", UNSET)

        _plan = d.pop("plan", UNSET)
        plan: BillingSummaryPlan | Unset
        if isinstance(_plan, Unset):
            plan = UNSET
        else:
            plan = check_billing_summary_plan(_plan)

        _managed_by = d.pop("managedBy", UNSET)
        managed_by: BillingSummaryManagedBy | Unset
        if isinstance(_managed_by, Unset):
            managed_by = UNSET
        else:
            managed_by = check_billing_summary_managed_by(_managed_by)

        _aws_marketplace = d.pop("awsMarketplace", UNSET)
        aws_marketplace: BillingSummaryAwsMarketplace | Unset
        if isinstance(_aws_marketplace, Unset):
            aws_marketplace = UNSET
        else:
            aws_marketplace = BillingSummaryAwsMarketplace.from_dict(_aws_marketplace)

        has_billing_account = d.pop("hasBillingAccount", UNSET)

        _subscription_status = d.pop("subscriptionStatus", UNSET)
        subscription_status: BillingSummarySubscriptionStatus | Unset
        if isinstance(_subscription_status, Unset):
            subscription_status = UNSET
        else:
            subscription_status = check_billing_summary_subscription_status(
                _subscription_status
            )

        current_period_end = d.pop("currentPeriodEnd", UNSET)

        cancel_at_period_end = d.pop("cancelAtPeriodEnd", UNSET)

        past_due_since = d.pop("pastDueSince", UNSET)

        buyer_region_count = d.pop("buyerRegionCount", UNSET)

        supplier_region_count = d.pop("supplierRegionCount", UNSET)

        _interval = d.pop("interval", UNSET)
        interval: BillingSummaryInterval | Unset
        if isinstance(_interval, Unset):
            interval = UNSET
        else:
            interval = check_billing_summary_interval(_interval)

        _available_plans = d.pop("availablePlans", UNSET)
        available_plans: list[BillingSummaryAvailablePlansItem] | Unset = UNSET
        if _available_plans is not UNSET:
            available_plans = []
            for available_plans_item_data in _available_plans:
                available_plans_item = BillingSummaryAvailablePlansItem.from_dict(
                    available_plans_item_data
                )

                available_plans.append(available_plans_item)

        current_price_label = d.pop("currentPriceLabel", UNSET)

        _current_price = d.pop("currentPrice", UNSET)
        current_price: PriceAmount | Unset
        if isinstance(_current_price, Unset):
            current_price = UNSET
        else:
            current_price = PriceAmount.from_dict(_current_price)

        current_total_label = d.pop("currentTotalLabel", UNSET)

        _current_total = d.pop("currentTotal", UNSET)
        current_total: PriceAmount | Unset
        if isinstance(_current_total, Unset):
            current_total = UNSET
        else:
            current_total = PriceAmount.from_dict(_current_total)

        _modules = d.pop("modules", UNSET)
        modules: list[BillingSummaryModulesItem] | Unset = UNSET
        if _modules is not UNSET:
            modules = []
            for modules_item_data in _modules:
                modules_item = check_billing_summary_modules_item(modules_item_data)

                modules.append(modules_item)

        _module_offers = d.pop("moduleOffers", UNSET)
        module_offers: list[ModuleOffer] | Unset = UNSET
        if _module_offers is not UNSET:
            module_offers = []
            for module_offers_item_data in _module_offers:
                module_offers_item = ModuleOffer.from_dict(module_offers_item_data)

                module_offers.append(module_offers_item)

        _pending_module_removal = d.pop("pendingModuleRemoval", UNSET)
        pending_module_removal: BillingSummaryPendingModuleRemoval | Unset
        if isinstance(_pending_module_removal, Unset):
            pending_module_removal = UNSET
        else:
            pending_module_removal = BillingSummaryPendingModuleRemoval.from_dict(
                _pending_module_removal
            )

        billing_summary = cls(
            billing_enabled=billing_enabled,
            plan=plan,
            managed_by=managed_by,
            aws_marketplace=aws_marketplace,
            has_billing_account=has_billing_account,
            subscription_status=subscription_status,
            current_period_end=current_period_end,
            cancel_at_period_end=cancel_at_period_end,
            past_due_since=past_due_since,
            buyer_region_count=buyer_region_count,
            supplier_region_count=supplier_region_count,
            interval=interval,
            available_plans=available_plans,
            current_price_label=current_price_label,
            current_price=current_price,
            current_total_label=current_total_label,
            current_total=current_total,
            modules=modules,
            module_offers=module_offers,
            pending_module_removal=pending_module_removal,
        )

        billing_summary.additional_properties = d
        return billing_summary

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
