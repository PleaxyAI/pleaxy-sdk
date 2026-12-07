from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.held_back_payment_input import HeldBackPaymentInput


T = TypeVar("T", bound="PayUnderProtestInput")


@_attrs_define
class PayUnderProtestInput:
    """
    Attributes:
        payment (Union[Unset, HeldBackPaymentInput]):
    """

    payment: Union[Unset, "HeldBackPaymentInput"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        payment: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.payment, Unset):
            payment = self.payment.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if payment is not UNSET:
            field_dict["payment"] = payment

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.held_back_payment_input import HeldBackPaymentInput

        d = src_dict.copy()
        _payment = d.pop("payment", UNSET)
        payment: Union[Unset, HeldBackPaymentInput]
        if isinstance(_payment, Unset):
            payment = UNSET
        else:
            payment = HeldBackPaymentInput.from_dict(_payment)

        pay_under_protest_input = cls(
            payment=payment,
        )

        pay_under_protest_input.additional_properties = d
        return pay_under_protest_input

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
