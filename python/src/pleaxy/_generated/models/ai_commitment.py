from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.ai_commitment_kind import AiCommitmentKind, check_ai_commitment_kind
from ..types import UNSET, Unset

T = TypeVar("T", bound="AiCommitment")


@_attrs_define
class AiCommitment:
    """
    Attributes:
        kind (Union[Unset, AiCommitmentKind]):
        amount (Union[Unset, float]):
        units (Union[Unset, float]):
        unit (Union[Unset, str]):
        term_start (Union[Unset, str]):
        term_end (Union[Unset, str]):
        price (Union[Unset, float]):
        overage_price (Union[Unset, float]):
    """

    kind: Union[Unset, AiCommitmentKind] = UNSET
    amount: Union[Unset, float] = UNSET
    units: Union[Unset, float] = UNSET
    unit: Union[Unset, str] = UNSET
    term_start: Union[Unset, str] = UNSET
    term_end: Union[Unset, str] = UNSET
    price: Union[Unset, float] = UNSET
    overage_price: Union[Unset, float] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        kind: Union[Unset, str] = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        amount = self.amount

        units = self.units

        unit = self.unit

        term_start = self.term_start

        term_end = self.term_end

        price = self.price

        overage_price = self.overage_price

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if amount is not UNSET:
            field_dict["amount"] = amount
        if units is not UNSET:
            field_dict["units"] = units
        if unit is not UNSET:
            field_dict["unit"] = unit
        if term_start is not UNSET:
            field_dict["termStart"] = term_start
        if term_end is not UNSET:
            field_dict["termEnd"] = term_end
        if price is not UNSET:
            field_dict["price"] = price
        if overage_price is not UNSET:
            field_dict["overagePrice"] = overage_price

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        _kind = d.pop("kind", UNSET)
        kind: Union[Unset, AiCommitmentKind]
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_ai_commitment_kind(_kind)

        amount = d.pop("amount", UNSET)

        units = d.pop("units", UNSET)

        unit = d.pop("unit", UNSET)

        term_start = d.pop("termStart", UNSET)

        term_end = d.pop("termEnd", UNSET)

        price = d.pop("price", UNSET)

        overage_price = d.pop("overagePrice", UNSET)

        ai_commitment = cls(
            kind=kind,
            amount=amount,
            units=units,
            unit=unit,
            term_start=term_start,
            term_end=term_end,
            price=price,
            overage_price=overage_price,
        )

        ai_commitment.additional_properties = d
        return ai_commitment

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
