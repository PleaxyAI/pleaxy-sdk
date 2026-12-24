from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.cloud_connection_billing_current_period_estimate_confidence import (
    CloudConnectionBillingCurrentPeriodEstimateConfidence,
    check_cloud_connection_billing_current_period_estimate_confidence,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cloud_service_cost import CloudServiceCost


T = TypeVar("T", bound="CloudConnectionBillingCurrentPeriodEstimate")


@_attrs_define
class CloudConnectionBillingCurrentPeriodEstimate:
    """
    Attributes:
        total_amount (float | Unset):
        forecast_amount (float | Unset):
        as_of (str | Unset):
        confidence (CloudConnectionBillingCurrentPeriodEstimateConfidence | Unset):
        currency (str | Unset):
        services (list[CloudServiceCost] | Unset):
    """

    total_amount: float | Unset = UNSET
    forecast_amount: float | Unset = UNSET
    as_of: str | Unset = UNSET
    confidence: CloudConnectionBillingCurrentPeriodEstimateConfidence | Unset = UNSET
    currency: str | Unset = UNSET
    services: list[CloudServiceCost] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        total_amount = self.total_amount

        forecast_amount = self.forecast_amount

        as_of = self.as_of

        confidence: str | Unset = UNSET
        if not isinstance(self.confidence, Unset):
            confidence = self.confidence

        currency = self.currency

        services: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.services, Unset):
            services = []
            for services_item_data in self.services:
                services_item = services_item_data.to_dict()
                services.append(services_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if total_amount is not UNSET:
            field_dict["totalAmount"] = total_amount
        if forecast_amount is not UNSET:
            field_dict["forecastAmount"] = forecast_amount
        if as_of is not UNSET:
            field_dict["asOf"] = as_of
        if confidence is not UNSET:
            field_dict["confidence"] = confidence
        if currency is not UNSET:
            field_dict["currency"] = currency
        if services is not UNSET:
            field_dict["services"] = services

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cloud_service_cost import CloudServiceCost

        d = dict(src_dict)
        total_amount = d.pop("totalAmount", UNSET)

        forecast_amount = d.pop("forecastAmount", UNSET)

        as_of = d.pop("asOf", UNSET)

        _confidence = d.pop("confidence", UNSET)
        confidence: CloudConnectionBillingCurrentPeriodEstimateConfidence | Unset
        if isinstance(_confidence, Unset):
            confidence = UNSET
        else:
            confidence = (
                check_cloud_connection_billing_current_period_estimate_confidence(
                    _confidence
                )
            )

        currency = d.pop("currency", UNSET)

        _services = d.pop("services", UNSET)
        services: list[CloudServiceCost] | Unset = UNSET
        if _services is not UNSET:
            services = []
            for services_item_data in _services:
                services_item = CloudServiceCost.from_dict(services_item_data)

                services.append(services_item)

        cloud_connection_billing_current_period_estimate = cls(
            total_amount=total_amount,
            forecast_amount=forecast_amount,
            as_of=as_of,
            confidence=confidence,
            currency=currency,
            services=services,
        )

        cloud_connection_billing_current_period_estimate.additional_properties = d
        return cloud_connection_billing_current_period_estimate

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
