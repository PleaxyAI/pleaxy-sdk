from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="StatementReachSendable")


@_attrs_define
class StatementReachSendable:
    """
    Attributes:
        documents_requested (Union[Unset, float]):
        payment_details_sent (Union[Unset, float]):
    """

    documents_requested: Union[Unset, float] = UNSET
    payment_details_sent: Union[Unset, float] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        documents_requested = self.documents_requested

        payment_details_sent = self.payment_details_sent

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if documents_requested is not UNSET:
            field_dict["documents_requested"] = documents_requested
        if payment_details_sent is not UNSET:
            field_dict["payment_details_sent"] = payment_details_sent

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        documents_requested = d.pop("documents_requested", UNSET)

        payment_details_sent = d.pop("payment_details_sent", UNSET)

        statement_reach_sendable = cls(
            documents_requested=documents_requested,
            payment_details_sent=payment_details_sent,
        )

        statement_reach_sendable.additional_properties = d
        return statement_reach_sendable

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
