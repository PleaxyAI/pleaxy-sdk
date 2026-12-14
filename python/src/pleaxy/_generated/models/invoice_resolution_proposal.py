from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
        kind (Union[Unset, InvoiceResolutionProposalKind]):
        note (Union[Unset, str]):
        codes (Union[Unset, List[InvoiceResolutionProposalCodesItem]]):
        by_name (Union[Unset, str]):
        at (Union[Unset, str]):
    """

    kind: Union[Unset, InvoiceResolutionProposalKind] = UNSET
    note: Union[Unset, str] = UNSET
    codes: Union[Unset, List[InvoiceResolutionProposalCodesItem]] = UNSET
    by_name: Union[Unset, str] = UNSET
    at: Union[Unset, str] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        kind: Union[Unset, str] = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        note = self.note

        codes: Union[Unset, List[str]] = UNSET
        if not isinstance(self.codes, Unset):
            codes = []
            for codes_item_data in self.codes:
                codes_item: str = codes_item_data
                codes.append(codes_item)

        by_name = self.by_name

        at = self.at

        field_dict: Dict[str, Any] = {}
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
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        _kind = d.pop("kind", UNSET)
        kind: Union[Unset, InvoiceResolutionProposalKind]
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_invoice_resolution_proposal_kind(_kind)

        note = d.pop("note", UNSET)

        codes = []
        _codes = d.pop("codes", UNSET)
        for codes_item_data in _codes or []:
            codes_item = check_invoice_resolution_proposal_codes_item(codes_item_data)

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
