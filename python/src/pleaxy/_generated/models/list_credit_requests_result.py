from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_credit_requests_result_credit_requests_item import (
        ListCreditRequestsResultCreditRequestsItem,
    )


T = TypeVar("T", bound="ListCreditRequestsResult")


@_attrs_define
class ListCreditRequestsResult:
    """
    Attributes:
        credit_requests (Union[Unset, List['ListCreditRequestsResultCreditRequestsItem']]):
    """

    credit_requests: Union[
        Unset, List["ListCreditRequestsResultCreditRequestsItem"]
    ] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        credit_requests: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.credit_requests, Unset):
            credit_requests = []
            for credit_requests_item_data in self.credit_requests:
                credit_requests_item = credit_requests_item_data.to_dict()
                credit_requests.append(credit_requests_item)

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if credit_requests is not UNSET:
            field_dict["creditRequests"] = credit_requests

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.list_credit_requests_result_credit_requests_item import (
            ListCreditRequestsResultCreditRequestsItem,
        )

        d = src_dict.copy()
        credit_requests = []
        _credit_requests = d.pop("creditRequests", UNSET)
        for credit_requests_item_data in _credit_requests or []:
            credit_requests_item = ListCreditRequestsResultCreditRequestsItem.from_dict(
                credit_requests_item_data
            )

            credit_requests.append(credit_requests_item)

        list_credit_requests_result = cls(
            credit_requests=credit_requests,
        )

        list_credit_requests_result.additional_properties = d
        return list_credit_requests_result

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
