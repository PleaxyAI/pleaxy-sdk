from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.supplier_risk_missing_documents_state import (
    SupplierRiskMissingDocumentsState,
    check_supplier_risk_missing_documents_state,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierRiskMissingDocuments")


@_attrs_define
class SupplierRiskMissingDocuments:
    """
    Attributes:
        state (SupplierRiskMissingDocumentsState | Unset):
        fields (list[str] | Unset):
    """

    state: SupplierRiskMissingDocumentsState | Unset = UNSET
    fields: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        fields: list[str] | Unset = UNSET
        if not isinstance(self.fields, Unset):
            fields = self.fields

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if state is not UNSET:
            field_dict["state"] = state
        if fields is not UNSET:
            field_dict["fields"] = fields

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _state = d.pop("state", UNSET)
        state: SupplierRiskMissingDocumentsState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_supplier_risk_missing_documents_state(_state)

        fields = cast(list[str], d.pop("fields", UNSET))

        supplier_risk_missing_documents = cls(
            state=state,
            fields=fields,
        )

        supplier_risk_missing_documents.additional_properties = d
        return supplier_risk_missing_documents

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
