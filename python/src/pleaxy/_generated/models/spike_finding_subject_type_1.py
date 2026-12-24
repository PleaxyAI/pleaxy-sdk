from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.spike_finding_subject_type_1_invoicer import (
    SpikeFindingSubjectType1Invoicer,
    check_spike_finding_subject_type_1_invoicer,
)
from ..models.spike_finding_subject_type_1_kind import (
    SpikeFindingSubjectType1Kind,
    check_spike_finding_subject_type_1_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SpikeFindingSubjectType1")


@_attrs_define
class SpikeFindingSubjectType1:
    """
    Attributes:
        kind (SpikeFindingSubjectType1Kind | Unset):
        key (str | Unset):
        invoicer_id (str | Unset):
        invoicer (SpikeFindingSubjectType1Invoicer | Unset):
        account (str | Unset):
        model (str | Unset):
        currency (str | Unset):
    """

    kind: SpikeFindingSubjectType1Kind | Unset = UNSET
    key: str | Unset = UNSET
    invoicer_id: str | Unset = UNSET
    invoicer: SpikeFindingSubjectType1Invoicer | Unset = UNSET
    account: str | Unset = UNSET
    model: str | Unset = UNSET
    currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        key = self.key

        invoicer_id = self.invoicer_id

        invoicer: str | Unset = UNSET
        if not isinstance(self.invoicer, Unset):
            invoicer = self.invoicer

        account = self.account

        model = self.model

        currency = self.currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if key is not UNSET:
            field_dict["key"] = key
        if invoicer_id is not UNSET:
            field_dict["invoicerId"] = invoicer_id
        if invoicer is not UNSET:
            field_dict["invoicer"] = invoicer
        if account is not UNSET:
            field_dict["account"] = account
        if model is not UNSET:
            field_dict["model"] = model
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: SpikeFindingSubjectType1Kind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_spike_finding_subject_type_1_kind(_kind)

        key = d.pop("key", UNSET)

        invoicer_id = d.pop("invoicerId", UNSET)

        _invoicer = d.pop("invoicer", UNSET)
        invoicer: SpikeFindingSubjectType1Invoicer | Unset
        if isinstance(_invoicer, Unset):
            invoicer = UNSET
        else:
            invoicer = check_spike_finding_subject_type_1_invoicer(_invoicer)

        account = d.pop("account", UNSET)

        model = d.pop("model", UNSET)

        currency = d.pop("currency", UNSET)

        spike_finding_subject_type_1 = cls(
            kind=kind,
            key=key,
            invoicer_id=invoicer_id,
            invoicer=invoicer,
            account=account,
            model=model,
            currency=currency,
        )

        spike_finding_subject_type_1.additional_properties = d
        return spike_finding_subject_type_1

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
