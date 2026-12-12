from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

T = TypeVar("T", bound="SupplierStatementSummaryStated")


@_attrs_define
class SupplierStatementSummaryStated:
    """
    Attributes:
        supplier_name (Union[Unset, str]):
        customer_name (Union[Unset, str]):
    """

    supplier_name: Union[Unset, str] = UNSET
    customer_name: Union[Unset, str] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        supplier_name = self.supplier_name

        customer_name = self.customer_name

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name
        if customer_name is not UNSET:
            field_dict["customerName"] = customer_name

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        supplier_name = d.pop("supplierName", UNSET)

        customer_name = d.pop("customerName", UNSET)

        supplier_statement_summary_stated = cls(
            supplier_name=supplier_name,
            customer_name=customer_name,
        )

        supplier_statement_summary_stated.additional_properties = d
        return supplier_statement_summary_stated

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
