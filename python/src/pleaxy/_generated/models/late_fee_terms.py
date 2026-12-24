from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.late_fee_terms_basis import LateFeeTermsBasis, check_late_fee_terms_basis
from ..models.late_fee_terms_statute import (
    LateFeeTermsStatute,
    check_late_fee_terms_statute,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.late_fee_terms_interest import LateFeeTermsInterest


T = TypeVar("T", bound="LateFeeTerms")


@_attrs_define
class LateFeeTerms:
    """
    Attributes:
        grace_days (float | Unset):
        basis (LateFeeTermsBasis | Unset):
        statute (LateFeeTermsStatute | Unset):
        statute_country (str | Unset):
        interest (LateFeeTermsInterest | Unset):
        fixed_charge (float | Unset):
    """

    grace_days: float | Unset = UNSET
    basis: LateFeeTermsBasis | Unset = UNSET
    statute: LateFeeTermsStatute | Unset = UNSET
    statute_country: str | Unset = UNSET
    interest: LateFeeTermsInterest | Unset = UNSET
    fixed_charge: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        grace_days = self.grace_days

        basis: str | Unset = UNSET
        if not isinstance(self.basis, Unset):
            basis = self.basis

        statute: str | Unset = UNSET
        if not isinstance(self.statute, Unset):
            statute = self.statute

        statute_country = self.statute_country

        interest: dict[str, Any] | Unset = UNSET
        if not isinstance(self.interest, Unset):
            interest = self.interest.to_dict()

        fixed_charge = self.fixed_charge

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if grace_days is not UNSET:
            field_dict["graceDays"] = grace_days
        if basis is not UNSET:
            field_dict["basis"] = basis
        if statute is not UNSET:
            field_dict["statute"] = statute
        if statute_country is not UNSET:
            field_dict["statuteCountry"] = statute_country
        if interest is not UNSET:
            field_dict["interest"] = interest
        if fixed_charge is not UNSET:
            field_dict["fixedCharge"] = fixed_charge

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.late_fee_terms_interest import LateFeeTermsInterest

        d = dict(src_dict)
        grace_days = d.pop("graceDays", UNSET)

        _basis = d.pop("basis", UNSET)
        basis: LateFeeTermsBasis | Unset
        if isinstance(_basis, Unset):
            basis = UNSET
        else:
            basis = check_late_fee_terms_basis(_basis)

        _statute = d.pop("statute", UNSET)
        statute: LateFeeTermsStatute | Unset
        if isinstance(_statute, Unset):
            statute = UNSET
        else:
            statute = check_late_fee_terms_statute(_statute)

        statute_country = d.pop("statuteCountry", UNSET)

        _interest = d.pop("interest", UNSET)
        interest: LateFeeTermsInterest | Unset
        if isinstance(_interest, Unset):
            interest = UNSET
        else:
            interest = LateFeeTermsInterest.from_dict(_interest)

        fixed_charge = d.pop("fixedCharge", UNSET)

        late_fee_terms = cls(
            grace_days=grace_days,
            basis=basis,
            statute=statute,
            statute_country=statute_country,
            interest=interest,
            fixed_charge=fixed_charge,
        )

        late_fee_terms.additional_properties = d
        return late_fee_terms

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
