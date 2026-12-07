from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.contract_clause_pay_by_type_2_from import (
    ContractClausePayByType2From,
    check_contract_clause_pay_by_type_2_from,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ContractClausePayByType2")


@_attrs_define
class ContractClausePayByType2:
    """
    Attributes:
        from_ (Union[Unset, ContractClausePayByType2From]):
        day (Union[Unset, float]):
    """

    from_: Union[Unset, ContractClausePayByType2From] = UNSET
    day: Union[Unset, float] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        from_: Union[Unset, str] = UNSET
        if not isinstance(self.from_, Unset):
            from_ = self.from_

        day = self.day

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if from_ is not UNSET:
            field_dict["from"] = from_
        if day is not UNSET:
            field_dict["day"] = day

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        _from_ = d.pop("from", UNSET)
        from_: Union[Unset, ContractClausePayByType2From]
        if isinstance(_from_, Unset):
            from_ = UNSET
        else:
            from_ = check_contract_clause_pay_by_type_2_from(_from_)

        day = d.pop("day", UNSET)

        contract_clause_pay_by_type_2 = cls(
            from_=from_,
            day=day,
        )

        contract_clause_pay_by_type_2.additional_properties = d
        return contract_clause_pay_by_type_2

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
