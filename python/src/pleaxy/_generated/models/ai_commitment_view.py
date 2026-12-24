from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.ai_commitment_view_kind import (
    AiCommitmentViewKind,
    check_ai_commitment_view_kind,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_commitment_view_ai import AiCommitmentViewAi


T = TypeVar("T", bound="AiCommitmentView")


@_attrs_define
class AiCommitmentView:
    """
    Attributes:
        kind (AiCommitmentViewKind | Unset):
        contract_id (str | Unset):
        contract_title (str | Unset):
        term_id (str | Unset):
        po_id (str | Unset):
        line_no (float | Unset):
        supplier (str | Unset):
        description (str | Unset):
        ai (AiCommitmentViewAi | Unset):
        currency (str | Unset):
        term_start (str | Unset):
        term_end (str | Unset):
        committed (float | Unset):
        used (float | Unset):
        remaining (float | Unset):
        used_pct (float | Unset):
        projected (float | Unset):
        unit (str | Unset):
    """

    kind: AiCommitmentViewKind | Unset = UNSET
    contract_id: str | Unset = UNSET
    contract_title: str | Unset = UNSET
    term_id: str | Unset = UNSET
    po_id: str | Unset = UNSET
    line_no: float | Unset = UNSET
    supplier: str | Unset = UNSET
    description: str | Unset = UNSET
    ai: AiCommitmentViewAi | Unset = UNSET
    currency: str | Unset = UNSET
    term_start: str | Unset = UNSET
    term_end: str | Unset = UNSET
    committed: float | Unset = UNSET
    used: float | Unset = UNSET
    remaining: float | Unset = UNSET
    used_pct: float | Unset = UNSET
    projected: float | Unset = UNSET
    unit: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        contract_id = self.contract_id

        contract_title = self.contract_title

        term_id = self.term_id

        po_id = self.po_id

        line_no = self.line_no

        supplier = self.supplier

        description = self.description

        ai: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ai, Unset):
            ai = self.ai.to_dict()

        currency = self.currency

        term_start = self.term_start

        term_end = self.term_end

        committed = self.committed

        used = self.used

        remaining = self.remaining

        used_pct = self.used_pct

        projected = self.projected

        unit = self.unit

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if contract_title is not UNSET:
            field_dict["contractTitle"] = contract_title
        if term_id is not UNSET:
            field_dict["termId"] = term_id
        if po_id is not UNSET:
            field_dict["poId"] = po_id
        if line_no is not UNSET:
            field_dict["lineNo"] = line_no
        if supplier is not UNSET:
            field_dict["supplier"] = supplier
        if description is not UNSET:
            field_dict["description"] = description
        if ai is not UNSET:
            field_dict["ai"] = ai
        if currency is not UNSET:
            field_dict["currency"] = currency
        if term_start is not UNSET:
            field_dict["termStart"] = term_start
        if term_end is not UNSET:
            field_dict["termEnd"] = term_end
        if committed is not UNSET:
            field_dict["committed"] = committed
        if used is not UNSET:
            field_dict["used"] = used
        if remaining is not UNSET:
            field_dict["remaining"] = remaining
        if used_pct is not UNSET:
            field_dict["usedPct"] = used_pct
        if projected is not UNSET:
            field_dict["projected"] = projected
        if unit is not UNSET:
            field_dict["unit"] = unit

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ai_commitment_view_ai import AiCommitmentViewAi

        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: AiCommitmentViewKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_ai_commitment_view_kind(_kind)

        contract_id = d.pop("contractId", UNSET)

        contract_title = d.pop("contractTitle", UNSET)

        term_id = d.pop("termId", UNSET)

        po_id = d.pop("poId", UNSET)

        line_no = d.pop("lineNo", UNSET)

        supplier = d.pop("supplier", UNSET)

        description = d.pop("description", UNSET)

        _ai = d.pop("ai", UNSET)
        ai: AiCommitmentViewAi | Unset
        if isinstance(_ai, Unset):
            ai = UNSET
        else:
            ai = AiCommitmentViewAi.from_dict(_ai)

        currency = d.pop("currency", UNSET)

        term_start = d.pop("termStart", UNSET)

        term_end = d.pop("termEnd", UNSET)

        committed = d.pop("committed", UNSET)

        used = d.pop("used", UNSET)

        remaining = d.pop("remaining", UNSET)

        used_pct = d.pop("usedPct", UNSET)

        projected = d.pop("projected", UNSET)

        unit = d.pop("unit", UNSET)

        ai_commitment_view = cls(
            kind=kind,
            contract_id=contract_id,
            contract_title=contract_title,
            term_id=term_id,
            po_id=po_id,
            line_no=line_no,
            supplier=supplier,
            description=description,
            ai=ai,
            currency=currency,
            term_start=term_start,
            term_end=term_end,
            committed=committed,
            used=used,
            remaining=remaining,
            used_pct=used_pct,
            projected=projected,
            unit=unit,
        )

        ai_commitment_view.additional_properties = d
        return ai_commitment_view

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
