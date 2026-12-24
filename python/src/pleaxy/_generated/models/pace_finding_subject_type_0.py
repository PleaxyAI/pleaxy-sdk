from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.pace_finding_subject_type_0_invoicer import (
    PaceFindingSubjectType0Invoicer,
    check_pace_finding_subject_type_0_invoicer,
)
from ..models.pace_finding_subject_type_0_kind import (
    PaceFindingSubjectType0Kind,
    check_pace_finding_subject_type_0_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="PaceFindingSubjectType0")


@_attrs_define
class PaceFindingSubjectType0:
    """
    Attributes:
        kind (PaceFindingSubjectType0Kind | Unset):
        key (str | Unset):
        invoicer_id (str | Unset):
        invoicer (PaceFindingSubjectType0Invoicer | Unset):
        account (str | Unset):
        currency (str | Unset):
    """

    kind: PaceFindingSubjectType0Kind | Unset = UNSET
    key: str | Unset = UNSET
    invoicer_id: str | Unset = UNSET
    invoicer: PaceFindingSubjectType0Invoicer | Unset = UNSET
    account: str | Unset = UNSET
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
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: PaceFindingSubjectType0Kind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_pace_finding_subject_type_0_kind(_kind)

        key = d.pop("key", UNSET)

        invoicer_id = d.pop("invoicerId", UNSET)

        _invoicer = d.pop("invoicer", UNSET)
        invoicer: PaceFindingSubjectType0Invoicer | Unset
        if isinstance(_invoicer, Unset):
            invoicer = UNSET
        else:
            invoicer = check_pace_finding_subject_type_0_invoicer(_invoicer)

        account = d.pop("account", UNSET)

        currency = d.pop("currency", UNSET)

        pace_finding_subject_type_0 = cls(
            kind=kind,
            key=key,
            invoicer_id=invoicer_id,
            invoicer=invoicer,
            account=account,
            currency=currency,
        )

        pace_finding_subject_type_0.additional_properties = d
        return pace_finding_subject_type_0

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
