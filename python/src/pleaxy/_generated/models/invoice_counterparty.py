from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invoice_counterparty_cloud_provider import (
    InvoiceCounterpartyCloudProvider,
    check_invoice_counterparty_cloud_provider,
)
from ..models.invoice_counterparty_feed_readiness import (
    InvoiceCounterpartyFeedReadiness,
    check_invoice_counterparty_feed_readiness,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_counterparty_open_purchase_orders_item import (
        InvoiceCounterpartyOpenPurchaseOrdersItem,
    )


T = TypeVar("T", bound="InvoiceCounterparty")


@_attrs_define
class InvoiceCounterparty:
    """
    Attributes:
        connection_id (str | Unset):
        name (str | Unset):
        region_name (str | Unset):
        currency (str | Unset):
        currencies (list[str] | Unset):
        payment_currency (str | Unset):
        open_purchase_orders (list[InvoiceCounterpartyOpenPurchaseOrdersItem] | Unset):
        invoice_feed_enabled (bool | Unset):
        invoice_feed_updated_at (str | Unset):
        feed_readiness (InvoiceCounterpartyFeedReadiness | Unset):
        feed_accepted_count (float | Unset):
        feed_last_accepted_at (str | Unset):
        feed_last_valid_at (str | Unset):
        feed_valid_count (float | Unset):
        approved_at (str | Unset):
        multiple_connections (bool | Unset):
        off_platform (bool | Unset):
        cloud_provider (InvoiceCounterpartyCloudProvider | Unset):
    """

    connection_id: str | Unset = UNSET
    name: str | Unset = UNSET
    region_name: str | Unset = UNSET
    currency: str | Unset = UNSET
    currencies: list[str] | Unset = UNSET
    payment_currency: str | Unset = UNSET
    open_purchase_orders: list[InvoiceCounterpartyOpenPurchaseOrdersItem] | Unset = (
        UNSET
    )
    invoice_feed_enabled: bool | Unset = UNSET
    invoice_feed_updated_at: str | Unset = UNSET
    feed_readiness: InvoiceCounterpartyFeedReadiness | Unset = UNSET
    feed_accepted_count: float | Unset = UNSET
    feed_last_accepted_at: str | Unset = UNSET
    feed_last_valid_at: str | Unset = UNSET
    feed_valid_count: float | Unset = UNSET
    approved_at: str | Unset = UNSET
    multiple_connections: bool | Unset = UNSET
    off_platform: bool | Unset = UNSET
    cloud_provider: InvoiceCounterpartyCloudProvider | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        connection_id = self.connection_id

        name = self.name

        region_name = self.region_name

        currency = self.currency

        currencies: list[str] | Unset = UNSET
        if not isinstance(self.currencies, Unset):
            currencies = self.currencies

        payment_currency = self.payment_currency

        open_purchase_orders: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.open_purchase_orders, Unset):
            open_purchase_orders = []
            for open_purchase_orders_item_data in self.open_purchase_orders:
                open_purchase_orders_item = open_purchase_orders_item_data.to_dict()
                open_purchase_orders.append(open_purchase_orders_item)

        invoice_feed_enabled = self.invoice_feed_enabled

        invoice_feed_updated_at = self.invoice_feed_updated_at

        feed_readiness: str | Unset = UNSET
        if not isinstance(self.feed_readiness, Unset):
            feed_readiness = self.feed_readiness

        feed_accepted_count = self.feed_accepted_count

        feed_last_accepted_at = self.feed_last_accepted_at

        feed_last_valid_at = self.feed_last_valid_at

        feed_valid_count = self.feed_valid_count

        approved_at = self.approved_at

        multiple_connections = self.multiple_connections

        off_platform = self.off_platform

        cloud_provider: str | Unset = UNSET
        if not isinstance(self.cloud_provider, Unset):
            cloud_provider = self.cloud_provider

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if connection_id is not UNSET:
            field_dict["connectionId"] = connection_id
        if name is not UNSET:
            field_dict["name"] = name
        if region_name is not UNSET:
            field_dict["regionName"] = region_name
        if currency is not UNSET:
            field_dict["currency"] = currency
        if currencies is not UNSET:
            field_dict["currencies"] = currencies
        if payment_currency is not UNSET:
            field_dict["paymentCurrency"] = payment_currency
        if open_purchase_orders is not UNSET:
            field_dict["openPurchaseOrders"] = open_purchase_orders
        if invoice_feed_enabled is not UNSET:
            field_dict["invoiceFeedEnabled"] = invoice_feed_enabled
        if invoice_feed_updated_at is not UNSET:
            field_dict["invoiceFeedUpdatedAt"] = invoice_feed_updated_at
        if feed_readiness is not UNSET:
            field_dict["feedReadiness"] = feed_readiness
        if feed_accepted_count is not UNSET:
            field_dict["feedAcceptedCount"] = feed_accepted_count
        if feed_last_accepted_at is not UNSET:
            field_dict["feedLastAcceptedAt"] = feed_last_accepted_at
        if feed_last_valid_at is not UNSET:
            field_dict["feedLastValidAt"] = feed_last_valid_at
        if feed_valid_count is not UNSET:
            field_dict["feedValidCount"] = feed_valid_count
        if approved_at is not UNSET:
            field_dict["approvedAt"] = approved_at
        if multiple_connections is not UNSET:
            field_dict["multipleConnections"] = multiple_connections
        if off_platform is not UNSET:
            field_dict["offPlatform"] = off_platform
        if cloud_provider is not UNSET:
            field_dict["cloudProvider"] = cloud_provider

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.invoice_counterparty_open_purchase_orders_item import (
            InvoiceCounterpartyOpenPurchaseOrdersItem,
        )

        d = dict(src_dict)
        connection_id = d.pop("connectionId", UNSET)

        name = d.pop("name", UNSET)

        region_name = d.pop("regionName", UNSET)

        currency = d.pop("currency", UNSET)

        currencies = cast(list[str], d.pop("currencies", UNSET))

        payment_currency = d.pop("paymentCurrency", UNSET)

        _open_purchase_orders = d.pop("openPurchaseOrders", UNSET)
        open_purchase_orders: (
            list[InvoiceCounterpartyOpenPurchaseOrdersItem] | Unset
        ) = UNSET
        if _open_purchase_orders is not UNSET:
            open_purchase_orders = []
            for open_purchase_orders_item_data in _open_purchase_orders:
                open_purchase_orders_item = (
                    InvoiceCounterpartyOpenPurchaseOrdersItem.from_dict(
                        open_purchase_orders_item_data
                    )
                )

                open_purchase_orders.append(open_purchase_orders_item)

        invoice_feed_enabled = d.pop("invoiceFeedEnabled", UNSET)

        invoice_feed_updated_at = d.pop("invoiceFeedUpdatedAt", UNSET)

        _feed_readiness = d.pop("feedReadiness", UNSET)
        feed_readiness: InvoiceCounterpartyFeedReadiness | Unset
        if isinstance(_feed_readiness, Unset):
            feed_readiness = UNSET
        else:
            feed_readiness = check_invoice_counterparty_feed_readiness(_feed_readiness)

        feed_accepted_count = d.pop("feedAcceptedCount", UNSET)

        feed_last_accepted_at = d.pop("feedLastAcceptedAt", UNSET)

        feed_last_valid_at = d.pop("feedLastValidAt", UNSET)

        feed_valid_count = d.pop("feedValidCount", UNSET)

        approved_at = d.pop("approvedAt", UNSET)

        multiple_connections = d.pop("multipleConnections", UNSET)

        off_platform = d.pop("offPlatform", UNSET)

        _cloud_provider = d.pop("cloudProvider", UNSET)
        cloud_provider: InvoiceCounterpartyCloudProvider | Unset
        if isinstance(_cloud_provider, Unset):
            cloud_provider = UNSET
        else:
            cloud_provider = check_invoice_counterparty_cloud_provider(_cloud_provider)

        invoice_counterparty = cls(
            connection_id=connection_id,
            name=name,
            region_name=region_name,
            currency=currency,
            currencies=currencies,
            payment_currency=payment_currency,
            open_purchase_orders=open_purchase_orders,
            invoice_feed_enabled=invoice_feed_enabled,
            invoice_feed_updated_at=invoice_feed_updated_at,
            feed_readiness=feed_readiness,
            feed_accepted_count=feed_accepted_count,
            feed_last_accepted_at=feed_last_accepted_at,
            feed_last_valid_at=feed_last_valid_at,
            feed_valid_count=feed_valid_count,
            approved_at=approved_at,
            multiple_connections=multiple_connections,
            off_platform=off_platform,
            cloud_provider=cloud_provider,
        )

        invoice_counterparty.additional_properties = d
        return invoice_counterparty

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
