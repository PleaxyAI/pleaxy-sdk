from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.ai_limit_credential_invoicer import (
    AiLimitCredentialInvoicer,
    check_ai_limit_credential_invoicer,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_limit_credential_aws import AiLimitCredentialAws
    from ..models.ai_limit_credential_azure import AiLimitCredentialAzure
    from ..models.ai_limit_credential_gcp import AiLimitCredentialGcp


T = TypeVar("T", bound="AiLimitCredential")


@_attrs_define
class AiLimitCredential:
    """
    Attributes:
        invoicer_id (str | Unset):
        invoicer (AiLimitCredentialInvoicer | Unset):
        aws (AiLimitCredentialAws | Unset):
        gcp (AiLimitCredentialGcp | Unset):
        azure (AiLimitCredentialAzure | Unset):
        key_hint (str | Unset):
        notify_email (str | Unset):
        created_at (str | Unset):
        created_by (str | Unset):
    """

    invoicer_id: str | Unset = UNSET
    invoicer: AiLimitCredentialInvoicer | Unset = UNSET
    aws: AiLimitCredentialAws | Unset = UNSET
    gcp: AiLimitCredentialGcp | Unset = UNSET
    azure: AiLimitCredentialAzure | Unset = UNSET
    key_hint: str | Unset = UNSET
    notify_email: str | Unset = UNSET
    created_at: str | Unset = UNSET
    created_by: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoicer_id = self.invoicer_id

        invoicer: str | Unset = UNSET
        if not isinstance(self.invoicer, Unset):
            invoicer = self.invoicer

        aws: dict[str, Any] | Unset = UNSET
        if not isinstance(self.aws, Unset):
            aws = self.aws.to_dict()

        gcp: dict[str, Any] | Unset = UNSET
        if not isinstance(self.gcp, Unset):
            gcp = self.gcp.to_dict()

        azure: dict[str, Any] | Unset = UNSET
        if not isinstance(self.azure, Unset):
            azure = self.azure.to_dict()

        key_hint = self.key_hint

        notify_email = self.notify_email

        created_at = self.created_at

        created_by = self.created_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoicer_id is not UNSET:
            field_dict["invoicerId"] = invoicer_id
        if invoicer is not UNSET:
            field_dict["invoicer"] = invoicer
        if aws is not UNSET:
            field_dict["aws"] = aws
        if gcp is not UNSET:
            field_dict["gcp"] = gcp
        if azure is not UNSET:
            field_dict["azure"] = azure
        if key_hint is not UNSET:
            field_dict["keyHint"] = key_hint
        if notify_email is not UNSET:
            field_dict["notifyEmail"] = notify_email
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ai_limit_credential_aws import AiLimitCredentialAws
        from ..models.ai_limit_credential_azure import AiLimitCredentialAzure
        from ..models.ai_limit_credential_gcp import AiLimitCredentialGcp

        d = dict(src_dict)
        invoicer_id = d.pop("invoicerId", UNSET)

        _invoicer = d.pop("invoicer", UNSET)
        invoicer: AiLimitCredentialInvoicer | Unset
        if isinstance(_invoicer, Unset):
            invoicer = UNSET
        else:
            invoicer = check_ai_limit_credential_invoicer(_invoicer)

        _aws = d.pop("aws", UNSET)
        aws: AiLimitCredentialAws | Unset
        if isinstance(_aws, Unset):
            aws = UNSET
        else:
            aws = AiLimitCredentialAws.from_dict(_aws)

        _gcp = d.pop("gcp", UNSET)
        gcp: AiLimitCredentialGcp | Unset
        if isinstance(_gcp, Unset):
            gcp = UNSET
        else:
            gcp = AiLimitCredentialGcp.from_dict(_gcp)

        _azure = d.pop("azure", UNSET)
        azure: AiLimitCredentialAzure | Unset
        if isinstance(_azure, Unset):
            azure = UNSET
        else:
            azure = AiLimitCredentialAzure.from_dict(_azure)

        key_hint = d.pop("keyHint", UNSET)

        notify_email = d.pop("notifyEmail", UNSET)

        created_at = d.pop("createdAt", UNSET)

        created_by = d.pop("createdBy", UNSET)

        ai_limit_credential = cls(
            invoicer_id=invoicer_id,
            invoicer=invoicer,
            aws=aws,
            gcp=gcp,
            azure=azure,
            key_hint=key_hint,
            notify_email=notify_email,
            created_at=created_at,
            created_by=created_by,
        )

        ai_limit_credential.additional_properties = d
        return ai_limit_credential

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
