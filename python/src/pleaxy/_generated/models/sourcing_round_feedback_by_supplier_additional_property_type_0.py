from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.sourcing_round_feedback_by_supplier_additional_property_type_0_kind import (
    SourcingRoundFeedbackBySupplierAdditionalPropertyType0Kind,
    check_sourcing_round_feedback_by_supplier_additional_property_type_0_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="SourcingRoundFeedbackBySupplierAdditionalPropertyType0")


@_attrs_define
class SourcingRoundFeedbackBySupplierAdditionalPropertyType0:
    """
    Attributes:
        kind (SourcingRoundFeedbackBySupplierAdditionalPropertyType0Kind | Unset):
        rank (float | Unset):
        of (float | Unset):
    """

    kind: SourcingRoundFeedbackBySupplierAdditionalPropertyType0Kind | Unset = UNSET
    rank: float | Unset = UNSET
    of: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        rank = self.rank

        of = self.of

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if rank is not UNSET:
            field_dict["rank"] = rank
        if of is not UNSET:
            field_dict["of"] = of

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: SourcingRoundFeedbackBySupplierAdditionalPropertyType0Kind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_sourcing_round_feedback_by_supplier_additional_property_type_0_kind(
                _kind
            )

        rank = d.pop("rank", UNSET)

        of = d.pop("of", UNSET)

        sourcing_round_feedback_by_supplier_additional_property_type_0 = cls(
            kind=kind,
            rank=rank,
            of=of,
        )

        sourcing_round_feedback_by_supplier_additional_property_type_0.additional_properties = d
        return sourcing_round_feedback_by_supplier_additional_property_type_0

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
