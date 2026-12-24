from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.ai_provider_last_sync_error_code import (
    AiProviderLastSyncErrorCode,
    check_ai_provider_last_sync_error_code,
)
from ..models.ai_provider_last_sync_status import (
    AiProviderLastSyncStatus,
    check_ai_provider_last_sync_status,
)
from ..models.ai_provider_provider import AiProviderProvider, check_ai_provider_provider
from ..models.ai_provider_status import AiProviderStatus, check_ai_provider_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_provider_confluent import AiProviderConfluent
    from ..models.ai_provider_credit_price import AiProviderCreditPrice
    from ..models.ai_provider_databricks import AiProviderDatabricks
    from ..models.ai_provider_datadog import AiProviderDatadog
    from ..models.ai_provider_github import AiProviderGithub
    from ..models.ai_provider_mongodb import AiProviderMongodb
    from ..models.ai_provider_snowflake import AiProviderSnowflake
    from ..models.ai_provider_twilio import AiProviderTwilio
    from ..models.ai_provider_vercel import AiProviderVercel
    from ..models.ai_provider_zoom import AiProviderZoom


T = TypeVar("T", bound="AiProvider")


@_attrs_define
class AiProvider:
    """
    Attributes:
        id (str):
        provider (AiProviderProvider | Unset):
        account_label (str | Unset):
        key_hint (str | Unset):
        status (AiProviderStatus | Unset):
        connected_at (str | Unset):
        connected_by (str | Unset):
        snowflake (AiProviderSnowflake | Unset):
        databricks (AiProviderDatabricks | Unset):
        github (AiProviderGithub | Unset):
        zoom (AiProviderZoom | Unset):
        datadog (AiProviderDatadog | Unset):
        twilio (AiProviderTwilio | Unset):
        mongodb (AiProviderMongodb | Unset):
        confluent (AiProviderConfluent | Unset):
        vercel (AiProviderVercel | Unset):
        credit_price (AiProviderCreditPrice | Unset):
        supplier_connection_id (str | Unset):
        last_synced_at (str | Unset):
        last_sync_status (AiProviderLastSyncStatus | Unset):
        last_sync_error (str | Unset):
        last_sync_error_code (AiProviderLastSyncErrorCode | Unset):
        currency (str | Unset):
    """

    id: str
    provider: AiProviderProvider | Unset = UNSET
    account_label: str | Unset = UNSET
    key_hint: str | Unset = UNSET
    status: AiProviderStatus | Unset = UNSET
    connected_at: str | Unset = UNSET
    connected_by: str | Unset = UNSET
    snowflake: AiProviderSnowflake | Unset = UNSET
    databricks: AiProviderDatabricks | Unset = UNSET
    github: AiProviderGithub | Unset = UNSET
    zoom: AiProviderZoom | Unset = UNSET
    datadog: AiProviderDatadog | Unset = UNSET
    twilio: AiProviderTwilio | Unset = UNSET
    mongodb: AiProviderMongodb | Unset = UNSET
    confluent: AiProviderConfluent | Unset = UNSET
    vercel: AiProviderVercel | Unset = UNSET
    credit_price: AiProviderCreditPrice | Unset = UNSET
    supplier_connection_id: str | Unset = UNSET
    last_synced_at: str | Unset = UNSET
    last_sync_status: AiProviderLastSyncStatus | Unset = UNSET
    last_sync_error: str | Unset = UNSET
    last_sync_error_code: AiProviderLastSyncErrorCode | Unset = UNSET
    currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        provider: str | Unset = UNSET
        if not isinstance(self.provider, Unset):
            provider = self.provider

        account_label = self.account_label

        key_hint = self.key_hint

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        connected_at = self.connected_at

        connected_by = self.connected_by

        snowflake: dict[str, Any] | Unset = UNSET
        if not isinstance(self.snowflake, Unset):
            snowflake = self.snowflake.to_dict()

        databricks: dict[str, Any] | Unset = UNSET
        if not isinstance(self.databricks, Unset):
            databricks = self.databricks.to_dict()

        github: dict[str, Any] | Unset = UNSET
        if not isinstance(self.github, Unset):
            github = self.github.to_dict()

        zoom: dict[str, Any] | Unset = UNSET
        if not isinstance(self.zoom, Unset):
            zoom = self.zoom.to_dict()

        datadog: dict[str, Any] | Unset = UNSET
        if not isinstance(self.datadog, Unset):
            datadog = self.datadog.to_dict()

        twilio: dict[str, Any] | Unset = UNSET
        if not isinstance(self.twilio, Unset):
            twilio = self.twilio.to_dict()

        mongodb: dict[str, Any] | Unset = UNSET
        if not isinstance(self.mongodb, Unset):
            mongodb = self.mongodb.to_dict()

        confluent: dict[str, Any] | Unset = UNSET
        if not isinstance(self.confluent, Unset):
            confluent = self.confluent.to_dict()

        vercel: dict[str, Any] | Unset = UNSET
        if not isinstance(self.vercel, Unset):
            vercel = self.vercel.to_dict()

        credit_price: dict[str, Any] | Unset = UNSET
        if not isinstance(self.credit_price, Unset):
            credit_price = self.credit_price.to_dict()

        supplier_connection_id = self.supplier_connection_id

        last_synced_at = self.last_synced_at

        last_sync_status: str | Unset = UNSET
        if not isinstance(self.last_sync_status, Unset):
            last_sync_status = self.last_sync_status

        last_sync_error = self.last_sync_error

        last_sync_error_code: str | Unset = UNSET
        if not isinstance(self.last_sync_error_code, Unset):
            last_sync_error_code = self.last_sync_error_code

        currency = self.currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if provider is not UNSET:
            field_dict["provider"] = provider
        if account_label is not UNSET:
            field_dict["accountLabel"] = account_label
        if key_hint is not UNSET:
            field_dict["keyHint"] = key_hint
        if status is not UNSET:
            field_dict["status"] = status
        if connected_at is not UNSET:
            field_dict["connectedAt"] = connected_at
        if connected_by is not UNSET:
            field_dict["connectedBy"] = connected_by
        if snowflake is not UNSET:
            field_dict["snowflake"] = snowflake
        if databricks is not UNSET:
            field_dict["databricks"] = databricks
        if github is not UNSET:
            field_dict["github"] = github
        if zoom is not UNSET:
            field_dict["zoom"] = zoom
        if datadog is not UNSET:
            field_dict["datadog"] = datadog
        if twilio is not UNSET:
            field_dict["twilio"] = twilio
        if mongodb is not UNSET:
            field_dict["mongodb"] = mongodb
        if confluent is not UNSET:
            field_dict["confluent"] = confluent
        if vercel is not UNSET:
            field_dict["vercel"] = vercel
        if credit_price is not UNSET:
            field_dict["creditPrice"] = credit_price
        if supplier_connection_id is not UNSET:
            field_dict["supplierConnectionId"] = supplier_connection_id
        if last_synced_at is not UNSET:
            field_dict["lastSyncedAt"] = last_synced_at
        if last_sync_status is not UNSET:
            field_dict["lastSyncStatus"] = last_sync_status
        if last_sync_error is not UNSET:
            field_dict["lastSyncError"] = last_sync_error
        if last_sync_error_code is not UNSET:
            field_dict["lastSyncErrorCode"] = last_sync_error_code
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ai_provider_confluent import AiProviderConfluent
        from ..models.ai_provider_credit_price import AiProviderCreditPrice
        from ..models.ai_provider_databricks import AiProviderDatabricks
        from ..models.ai_provider_datadog import AiProviderDatadog
        from ..models.ai_provider_github import AiProviderGithub
        from ..models.ai_provider_mongodb import AiProviderMongodb
        from ..models.ai_provider_snowflake import AiProviderSnowflake
        from ..models.ai_provider_twilio import AiProviderTwilio
        from ..models.ai_provider_vercel import AiProviderVercel
        from ..models.ai_provider_zoom import AiProviderZoom

        d = dict(src_dict)
        id = d.pop("id")

        _provider = d.pop("provider", UNSET)
        provider: AiProviderProvider | Unset
        if isinstance(_provider, Unset):
            provider = UNSET
        else:
            provider = check_ai_provider_provider(_provider)

        account_label = d.pop("accountLabel", UNSET)

        key_hint = d.pop("keyHint", UNSET)

        _status = d.pop("status", UNSET)
        status: AiProviderStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_ai_provider_status(_status)

        connected_at = d.pop("connectedAt", UNSET)

        connected_by = d.pop("connectedBy", UNSET)

        _snowflake = d.pop("snowflake", UNSET)
        snowflake: AiProviderSnowflake | Unset
        if isinstance(_snowflake, Unset):
            snowflake = UNSET
        else:
            snowflake = AiProviderSnowflake.from_dict(_snowflake)

        _databricks = d.pop("databricks", UNSET)
        databricks: AiProviderDatabricks | Unset
        if isinstance(_databricks, Unset):
            databricks = UNSET
        else:
            databricks = AiProviderDatabricks.from_dict(_databricks)

        _github = d.pop("github", UNSET)
        github: AiProviderGithub | Unset
        if isinstance(_github, Unset):
            github = UNSET
        else:
            github = AiProviderGithub.from_dict(_github)

        _zoom = d.pop("zoom", UNSET)
        zoom: AiProviderZoom | Unset
        if isinstance(_zoom, Unset):
            zoom = UNSET
        else:
            zoom = AiProviderZoom.from_dict(_zoom)

        _datadog = d.pop("datadog", UNSET)
        datadog: AiProviderDatadog | Unset
        if isinstance(_datadog, Unset):
            datadog = UNSET
        else:
            datadog = AiProviderDatadog.from_dict(_datadog)

        _twilio = d.pop("twilio", UNSET)
        twilio: AiProviderTwilio | Unset
        if isinstance(_twilio, Unset):
            twilio = UNSET
        else:
            twilio = AiProviderTwilio.from_dict(_twilio)

        _mongodb = d.pop("mongodb", UNSET)
        mongodb: AiProviderMongodb | Unset
        if isinstance(_mongodb, Unset):
            mongodb = UNSET
        else:
            mongodb = AiProviderMongodb.from_dict(_mongodb)

        _confluent = d.pop("confluent", UNSET)
        confluent: AiProviderConfluent | Unset
        if isinstance(_confluent, Unset):
            confluent = UNSET
        else:
            confluent = AiProviderConfluent.from_dict(_confluent)

        _vercel = d.pop("vercel", UNSET)
        vercel: AiProviderVercel | Unset
        if isinstance(_vercel, Unset):
            vercel = UNSET
        else:
            vercel = AiProviderVercel.from_dict(_vercel)

        _credit_price = d.pop("creditPrice", UNSET)
        credit_price: AiProviderCreditPrice | Unset
        if isinstance(_credit_price, Unset):
            credit_price = UNSET
        else:
            credit_price = AiProviderCreditPrice.from_dict(_credit_price)

        supplier_connection_id = d.pop("supplierConnectionId", UNSET)

        last_synced_at = d.pop("lastSyncedAt", UNSET)

        _last_sync_status = d.pop("lastSyncStatus", UNSET)
        last_sync_status: AiProviderLastSyncStatus | Unset
        if isinstance(_last_sync_status, Unset):
            last_sync_status = UNSET
        else:
            last_sync_status = check_ai_provider_last_sync_status(_last_sync_status)

        last_sync_error = d.pop("lastSyncError", UNSET)

        _last_sync_error_code = d.pop("lastSyncErrorCode", UNSET)
        last_sync_error_code: AiProviderLastSyncErrorCode | Unset
        if isinstance(_last_sync_error_code, Unset):
            last_sync_error_code = UNSET
        else:
            last_sync_error_code = check_ai_provider_last_sync_error_code(
                _last_sync_error_code
            )

        currency = d.pop("currency", UNSET)

        ai_provider = cls(
            id=id,
            provider=provider,
            account_label=account_label,
            key_hint=key_hint,
            status=status,
            connected_at=connected_at,
            connected_by=connected_by,
            snowflake=snowflake,
            databricks=databricks,
            github=github,
            zoom=zoom,
            datadog=datadog,
            twilio=twilio,
            mongodb=mongodb,
            confluent=confluent,
            vercel=vercel,
            credit_price=credit_price,
            supplier_connection_id=supplier_connection_id,
            last_synced_at=last_synced_at,
            last_sync_status=last_sync_status,
            last_sync_error=last_sync_error,
            last_sync_error_code=last_sync_error_code,
            currency=currency,
        )

        ai_provider.additional_properties = d
        return ai_provider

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
