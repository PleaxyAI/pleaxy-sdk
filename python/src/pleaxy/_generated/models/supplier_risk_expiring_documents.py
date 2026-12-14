from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.supplier_risk_expiring_documents_state import (
    SupplierRiskExpiringDocumentsState,
    check_supplier_risk_expiring_documents_state,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.supplier_risk_expiring_documents_documents_item import (
        SupplierRiskExpiringDocumentsDocumentsItem,
    )


T = TypeVar("T", bound="SupplierRiskExpiringDocuments")


@_attrs_define
class SupplierRiskExpiringDocuments:
    """
    Attributes:
        state (Union[Unset, SupplierRiskExpiringDocumentsState]):
        documents (Union[Unset, List['SupplierRiskExpiringDocumentsDocumentsItem']]):
    """

    state: Union[Unset, SupplierRiskExpiringDocumentsState] = UNSET
    documents: Union[Unset, List["SupplierRiskExpiringDocumentsDocumentsItem"]] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        documents: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.documents, Unset):
            documents = []
            for documents_item_data in self.documents:
                documents_item = documents_item_data.to_dict()
                documents.append(documents_item)

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if state is not UNSET:
            field_dict["state"] = state
        if documents is not UNSET:
            field_dict["documents"] = documents

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.supplier_risk_expiring_documents_documents_item import (
            SupplierRiskExpiringDocumentsDocumentsItem,
        )

        d = src_dict.copy()
        _state = d.pop("state", UNSET)
        state: Union[Unset, SupplierRiskExpiringDocumentsState]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_supplier_risk_expiring_documents_state(_state)

        documents = []
        _documents = d.pop("documents", UNSET)
        for documents_item_data in _documents or []:
            documents_item = SupplierRiskExpiringDocumentsDocumentsItem.from_dict(
                documents_item_data
            )

            documents.append(documents_item)

        supplier_risk_expiring_documents = cls(
            state=state,
            documents=documents,
        )

        supplier_risk_expiring_documents.additional_properties = d
        return supplier_risk_expiring_documents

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
