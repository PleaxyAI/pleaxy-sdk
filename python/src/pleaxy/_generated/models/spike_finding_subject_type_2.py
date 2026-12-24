from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.spike_finding_subject_type_2_kind import (
    SpikeFindingSubjectType2Kind,
    check_spike_finding_subject_type_2_kind,
)
from ..models.spike_finding_subject_type_2_provider import (
    SpikeFindingSubjectType2Provider,
    check_spike_finding_subject_type_2_provider,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SpikeFindingSubjectType2")


@_attrs_define
class SpikeFindingSubjectType2:
    """
    Attributes:
        kind (SpikeFindingSubjectType2Kind | Unset):
        key (str | Unset):
        connection_id (str | Unset):
        provider (SpikeFindingSubjectType2Provider | Unset):
        account (str | Unset):
        currency (str | Unset):
    """

    kind: SpikeFindingSubjectType2Kind | Unset = UNSET
    key: str | Unset = UNSET
    connection_id: str | Unset = UNSET
    provider: SpikeFindingSubjectType2Provider | Unset = UNSET
    account: str | Unset = UNSET
    currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        key = self.key

        connection_id = self.connection_id

        provider: str | Unset = UNSET
        if not isinstance(self.provider, Unset):
            provider = self.provider

        account = self.account

        currency = self.currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if key is not UNSET:
            field_dict["key"] = key
        if connection_id is not UNSET:
            field_dict["connectionId"] = connection_id
        if provider is not UNSET:
            field_dict["provider"] = provider
        if account is not UNSET:
            field_dict["account"] = account
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: SpikeFindingSubjectType2Kind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_spike_finding_subject_type_2_kind(_kind)

        key = d.pop("key", UNSET)

        connection_id = d.pop("connectionId", UNSET)

        _provider = d.pop("provider", UNSET)
        provider: SpikeFindingSubjectType2Provider | Unset
        if isinstance(_provider, Unset):
            provider = UNSET
        else:
            provider = check_spike_finding_subject_type_2_provider(_provider)

        account = d.pop("account", UNSET)

        currency = d.pop("currency", UNSET)

        spike_finding_subject_type_2 = cls(
            kind=kind,
            key=key,
            connection_id=connection_id,
            provider=provider,
            account=account,
            currency=currency,
        )

        spike_finding_subject_type_2.additional_properties = d
        return spike_finding_subject_type_2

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
