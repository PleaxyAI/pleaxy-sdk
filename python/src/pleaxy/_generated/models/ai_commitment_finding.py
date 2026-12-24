from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.ai_commitment_finding_type import (
    AiCommitmentFindingType,
    check_ai_commitment_finding_type,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="AiCommitmentFinding")


@_attrs_define
class AiCommitmentFinding:
    """
    Attributes:
        type_ (AiCommitmentFindingType | Unset):
        term_id (str | Unset):
        description (str | Unset):
        committed (float | Unset):
        projected (float | Unset):
        window_start (str | Unset):
        window_end (str | Unset):
        excess (float | Unset):
        contract_id (str | Unset):
        contract_title (str | Unset):
        supplier (str | Unset):
        currency (str | Unset):
    """

    type_: AiCommitmentFindingType | Unset = UNSET
    term_id: str | Unset = UNSET
    description: str | Unset = UNSET
    committed: float | Unset = UNSET
    projected: float | Unset = UNSET
    window_start: str | Unset = UNSET
    window_end: str | Unset = UNSET
    excess: float | Unset = UNSET
    contract_id: str | Unset = UNSET
    contract_title: str | Unset = UNSET
    supplier: str | Unset = UNSET
    currency: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        type_: str | Unset = UNSET
        if not isinstance(self.type_, Unset):
            type_ = self.type_

        term_id = self.term_id

        description = self.description

        committed = self.committed

        projected = self.projected

        window_start = self.window_start

        window_end = self.window_end

        excess = self.excess

        contract_id = self.contract_id

        contract_title = self.contract_title

        supplier = self.supplier

        currency = self.currency

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if type_ is not UNSET:
            field_dict["type"] = type_
        if term_id is not UNSET:
            field_dict["termId"] = term_id
        if description is not UNSET:
            field_dict["description"] = description
        if committed is not UNSET:
            field_dict["committed"] = committed
        if projected is not UNSET:
            field_dict["projected"] = projected
        if window_start is not UNSET:
            field_dict["windowStart"] = window_start
        if window_end is not UNSET:
            field_dict["windowEnd"] = window_end
        if excess is not UNSET:
            field_dict["excess"] = excess
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if contract_title is not UNSET:
            field_dict["contractTitle"] = contract_title
        if supplier is not UNSET:
            field_dict["supplier"] = supplier
        if currency is not UNSET:
            field_dict["currency"] = currency

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _type_ = d.pop("type", UNSET)
        type_: AiCommitmentFindingType | Unset
        if isinstance(_type_, Unset):
            type_ = UNSET
        else:
            type_ = check_ai_commitment_finding_type(_type_)

        term_id = d.pop("termId", UNSET)

        description = d.pop("description", UNSET)

        committed = d.pop("committed", UNSET)

        projected = d.pop("projected", UNSET)

        window_start = d.pop("windowStart", UNSET)

        window_end = d.pop("windowEnd", UNSET)

        excess = d.pop("excess", UNSET)

        contract_id = d.pop("contractId", UNSET)

        contract_title = d.pop("contractTitle", UNSET)

        supplier = d.pop("supplier", UNSET)

        currency = d.pop("currency", UNSET)

        ai_commitment_finding = cls(
            type_=type_,
            term_id=term_id,
            description=description,
            committed=committed,
            projected=projected,
            window_start=window_start,
            window_end=window_end,
            excess=excess,
            contract_id=contract_id,
            contract_title=contract_title,
            supplier=supplier,
            currency=currency,
        )

        ai_commitment_finding.additional_properties = d
        return ai_commitment_finding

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
