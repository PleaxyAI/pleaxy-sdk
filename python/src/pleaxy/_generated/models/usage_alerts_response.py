from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sensitivity_preset import SensitivityPreset
    from ..models.usage_alert_currency import UsageAlertCurrency
    from ..models.usage_alert_settings import UsageAlertSettings
    from ..models.usage_alert_view import UsageAlertView


T = TypeVar("T", bound="UsageAlertsResponse")


@_attrs_define
class UsageAlertsResponse:
    """
    Attributes:
        period (str | Unset):
        settings (UsageAlertSettings | Unset):
        preset (SensitivityPreset | Unset):
        currencies (list[UsageAlertCurrency] | Unset):
        alerts (list[UsageAlertView] | Unset):
        generated_at (str | Unset):
    """

    period: str | Unset = UNSET
    settings: UsageAlertSettings | Unset = UNSET
    preset: SensitivityPreset | Unset = UNSET
    currencies: list[UsageAlertCurrency] | Unset = UNSET
    alerts: list[UsageAlertView] | Unset = UNSET
    generated_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period = self.period

        settings: dict[str, Any] | Unset = UNSET
        if not isinstance(self.settings, Unset):
            settings = self.settings.to_dict()

        preset: dict[str, Any] | Unset = UNSET
        if not isinstance(self.preset, Unset):
            preset = self.preset.to_dict()

        currencies: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.currencies, Unset):
            currencies = []
            for currencies_item_data in self.currencies:
                currencies_item = currencies_item_data.to_dict()
                currencies.append(currencies_item)

        alerts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.alerts, Unset):
            alerts = []
            for alerts_item_data in self.alerts:
                alerts_item = alerts_item_data.to_dict()
                alerts.append(alerts_item)

        generated_at = self.generated_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if period is not UNSET:
            field_dict["period"] = period
        if settings is not UNSET:
            field_dict["settings"] = settings
        if preset is not UNSET:
            field_dict["preset"] = preset
        if currencies is not UNSET:
            field_dict["currencies"] = currencies
        if alerts is not UNSET:
            field_dict["alerts"] = alerts
        if generated_at is not UNSET:
            field_dict["generatedAt"] = generated_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sensitivity_preset import SensitivityPreset
        from ..models.usage_alert_currency import UsageAlertCurrency
        from ..models.usage_alert_settings import UsageAlertSettings
        from ..models.usage_alert_view import UsageAlertView

        d = dict(src_dict)
        period = d.pop("period", UNSET)

        _settings = d.pop("settings", UNSET)
        settings: UsageAlertSettings | Unset
        if isinstance(_settings, Unset):
            settings = UNSET
        else:
            settings = UsageAlertSettings.from_dict(_settings)

        _preset = d.pop("preset", UNSET)
        preset: SensitivityPreset | Unset
        if isinstance(_preset, Unset):
            preset = UNSET
        else:
            preset = SensitivityPreset.from_dict(_preset)

        _currencies = d.pop("currencies", UNSET)
        currencies: list[UsageAlertCurrency] | Unset = UNSET
        if _currencies is not UNSET:
            currencies = []
            for currencies_item_data in _currencies:
                currencies_item = UsageAlertCurrency.from_dict(currencies_item_data)

                currencies.append(currencies_item)

        _alerts = d.pop("alerts", UNSET)
        alerts: list[UsageAlertView] | Unset = UNSET
        if _alerts is not UNSET:
            alerts = []
            for alerts_item_data in _alerts:
                alerts_item = UsageAlertView.from_dict(alerts_item_data)

                alerts.append(alerts_item)

        generated_at = d.pop("generatedAt", UNSET)

        usage_alerts_response = cls(
            period=period,
            settings=settings,
            preset=preset,
            currencies=currencies,
            alerts=alerts,
            generated_at=generated_at,
        )

        usage_alerts_response.additional_properties = d
        return usage_alerts_response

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
