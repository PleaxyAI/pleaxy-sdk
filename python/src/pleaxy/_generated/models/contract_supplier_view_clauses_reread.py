from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.contract_supplier_view_clauses_reread_status import (
    ContractSupplierViewClausesRereadStatus,
    check_contract_supplier_view_clauses_reread_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractSupplierViewClausesReread")


@_attrs_define
class ContractSupplierViewClausesReread:
    """
    Attributes:
        status (ContractSupplierViewClausesRereadStatus | Unset):
        started_at (str | Unset):
        finished_at (str | Unset):
        documents (float | Unset):
        of (float | Unset):
    """

    status: ContractSupplierViewClausesRereadStatus | Unset = UNSET
    started_at: str | Unset = UNSET
    finished_at: str | Unset = UNSET
    documents: float | Unset = UNSET
    of: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        started_at = self.started_at

        finished_at = self.finished_at

        documents = self.documents

        of = self.of

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if finished_at is not UNSET:
            field_dict["finishedAt"] = finished_at
        if documents is not UNSET:
            field_dict["documents"] = documents
        if of is not UNSET:
            field_dict["of"] = of

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: ContractSupplierViewClausesRereadStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_contract_supplier_view_clauses_reread_status(_status)

        started_at = d.pop("startedAt", UNSET)

        finished_at = d.pop("finishedAt", UNSET)

        documents = d.pop("documents", UNSET)

        of = d.pop("of", UNSET)

        contract_supplier_view_clauses_reread = cls(
            status=status,
            started_at=started_at,
            finished_at=finished_at,
            documents=documents,
            of=of,
        )

        contract_supplier_view_clauses_reread.additional_properties = d
        return contract_supplier_view_clauses_reread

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
