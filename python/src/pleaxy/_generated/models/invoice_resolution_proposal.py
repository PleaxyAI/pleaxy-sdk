from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invoice_resolution_proposal_codes_item import (
    InvoiceResolutionProposalCodesItem,
    check_invoice_resolution_proposal_codes_item,
)
from ..models.invoice_resolution_proposal_kind import (
    InvoiceResolutionProposalKind,
    check_invoice_resolution_proposal_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="InvoiceResolutionProposal")


@_attrs_define
class InvoiceResolutionProposal:
    """
    Attributes:
        kind (InvoiceResolutionProposalKind | Unset):
        note (str | Unset):
        codes (list[InvoiceResolutionProposalCodesItem] | Unset):
        by_name (str | Unset):
        at (str | Unset):
    """

    kind: InvoiceResolutionProposalKind | Unset = UNSET
    note: str | Unset = UNSET
    codes: list[InvoiceResolutionProposalCodesItem] | Unset = UNSET
    by_name: str | Unset = UNSET
    at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        note = self.note

        codes: list[str] | Unset = UNSET
        if not isinstance(self.codes, Unset):
            codes = []
            for codes_item_data in self.codes:
                codes_item: str = codes_item_data
                codes.append(codes_item)

        by_name = self.by_name

        at = self.at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if note is not UNSET:
            field_dict["note"] = note
        if codes is not UNSET:
            field_dict["codes"] = codes
        if by_name is not UNSET:
            field_dict["byName"] = by_name
        if at is not UNSET:
            field_dict["at"] = at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: InvoiceResolutionProposalKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_invoice_resolution_proposal_kind(_kind)

        note = d.pop("note", UNSET)

        _codes = d.pop("codes", UNSET)
        codes: list[InvoiceResolutionProposalCodesItem] | Unset = UNSET
        if _codes is not UNSET:
            codes = []
            for codes_item_data in _codes:
                codes_item = check_invoice_resolution_proposal_codes_item(
                    codes_item_data
                )

                codes.append(codes_item)

        by_name = d.pop("byName", UNSET)

        at = d.pop("at", UNSET)

        invoice_resolution_proposal = cls(
            kind=kind,
            note=note,
            codes=codes,
            by_name=by_name,
            at=at,
        )

        invoice_resolution_proposal.additional_properties = d
        return invoice_resolution_proposal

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
