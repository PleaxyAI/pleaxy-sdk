from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
        status (Union[Unset, ContractSupplierViewClausesRereadStatus]):
        started_at (Union[Unset, str]):
        finished_at (Union[Unset, str]):
        documents (Union[Unset, float]):
        of (Union[Unset, float]):
    """

    status: Union[Unset, ContractSupplierViewClausesRereadStatus] = UNSET
    started_at: Union[Unset, str] = UNSET
    finished_at: Union[Unset, str] = UNSET
    documents: Union[Unset, float] = UNSET
    of: Union[Unset, float] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        started_at = self.started_at

        finished_at = self.finished_at

        documents = self.documents

        of = self.of

        field_dict: Dict[str, Any] = {}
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
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        _status = d.pop("status", UNSET)
        status: Union[Unset, ContractSupplierViewClausesRereadStatus]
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
    def additional_keys(self) -> List[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
