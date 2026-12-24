from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.create_api_key_result_procurement_role import (
    CreateApiKeyResultProcurementRole,
    check_create_api_key_result_procurement_role,
)
from ..models.create_api_key_result_role import (
    CreateApiKeyResultRole,
    check_create_api_key_result_role,
)
from ..models.create_api_key_result_scopes_item import (
    CreateApiKeyResultScopesItem,
    check_create_api_key_result_scopes_item,
)
from ..models.create_api_key_result_supplier_role import (
    CreateApiKeyResultSupplierRole,
    check_create_api_key_result_supplier_role,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreateApiKeyResult")


@_attrs_define
class CreateApiKeyResult:
    """
    Attributes:
        api_key (str | Unset):
        key_id (str | Unset):
        region_id (str | Unset):
        role (CreateApiKeyResultRole | Unset):
        procurement_role (CreateApiKeyResultProcurementRole | Unset):
        supplier_role (CreateApiKeyResultSupplierRole | Unset):
        scopes (list[CreateApiKeyResultScopesItem] | Unset):
        label (str | Unset):
        created_at (str | Unset):
        created_by (str | Unset):
        revoked (bool | Unset):
    """

    api_key: str | Unset = UNSET
    key_id: str | Unset = UNSET
    region_id: str | Unset = UNSET
    role: CreateApiKeyResultRole | Unset = UNSET
    procurement_role: CreateApiKeyResultProcurementRole | Unset = UNSET
    supplier_role: CreateApiKeyResultSupplierRole | Unset = UNSET
    scopes: list[CreateApiKeyResultScopesItem] | Unset = UNSET
    label: str | Unset = UNSET
    created_at: str | Unset = UNSET
    created_by: str | Unset = UNSET
    revoked: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        api_key = self.api_key

        key_id = self.key_id

        region_id = self.region_id

        role: str | Unset = UNSET
        if not isinstance(self.role, Unset):
            role = self.role

        procurement_role: str | Unset = UNSET
        if not isinstance(self.procurement_role, Unset):
            procurement_role = self.procurement_role

        supplier_role: str | Unset = UNSET
        if not isinstance(self.supplier_role, Unset):
            supplier_role = self.supplier_role

        scopes: list[str] | Unset = UNSET
        if not isinstance(self.scopes, Unset):
            scopes = []
            for scopes_item_data in self.scopes:
                scopes_item: str = scopes_item_data
                scopes.append(scopes_item)

        label = self.label

        created_at = self.created_at

        created_by = self.created_by

        revoked = self.revoked

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if api_key is not UNSET:
            field_dict["apiKey"] = api_key
        if key_id is not UNSET:
            field_dict["keyId"] = key_id
        if region_id is not UNSET:
            field_dict["regionId"] = region_id
        if role is not UNSET:
            field_dict["role"] = role
        if procurement_role is not UNSET:
            field_dict["procurementRole"] = procurement_role
        if supplier_role is not UNSET:
            field_dict["supplierRole"] = supplier_role
        if scopes is not UNSET:
            field_dict["scopes"] = scopes
        if label is not UNSET:
            field_dict["label"] = label
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if revoked is not UNSET:
            field_dict["revoked"] = revoked

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        api_key = d.pop("apiKey", UNSET)

        key_id = d.pop("keyId", UNSET)

        region_id = d.pop("regionId", UNSET)

        _role = d.pop("role", UNSET)
        role: CreateApiKeyResultRole | Unset
        if isinstance(_role, Unset):
            role = UNSET
        else:
            role = check_create_api_key_result_role(_role)

        _procurement_role = d.pop("procurementRole", UNSET)
        procurement_role: CreateApiKeyResultProcurementRole | Unset
        if isinstance(_procurement_role, Unset):
            procurement_role = UNSET
        else:
            procurement_role = check_create_api_key_result_procurement_role(
                _procurement_role
            )

        _supplier_role = d.pop("supplierRole", UNSET)
        supplier_role: CreateApiKeyResultSupplierRole | Unset
        if isinstance(_supplier_role, Unset):
            supplier_role = UNSET
        else:
            supplier_role = check_create_api_key_result_supplier_role(_supplier_role)

        _scopes = d.pop("scopes", UNSET)
        scopes: list[CreateApiKeyResultScopesItem] | Unset = UNSET
        if _scopes is not UNSET:
            scopes = []
            for scopes_item_data in _scopes:
                scopes_item = check_create_api_key_result_scopes_item(scopes_item_data)

                scopes.append(scopes_item)

        label = d.pop("label", UNSET)

        created_at = d.pop("createdAt", UNSET)

        created_by = d.pop("createdBy", UNSET)

        revoked = d.pop("revoked", UNSET)

        create_api_key_result = cls(
            api_key=api_key,
            key_id=key_id,
            region_id=region_id,
            role=role,
            procurement_role=procurement_role,
            supplier_role=supplier_role,
            scopes=scopes,
            label=label,
            created_at=created_at,
            created_by=created_by,
            revoked=revoked,
        )

        create_api_key_result.additional_properties = d
        return create_api_key_result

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
