from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.claim_answer_draft_kind import (
    ClaimAnswerDraftKind,
    check_claim_answer_draft_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="ClaimAnswerDraft")


@_attrs_define
class ClaimAnswerDraft:
    """
    Attributes:
        kind (ClaimAnswerDraftKind | Unset):
        reason (str | Unset):
        at (str | Unset):
        by_name (str | Unset):
        by_agent (bool | Unset):
    """

    kind: ClaimAnswerDraftKind | Unset = UNSET
    reason: str | Unset = UNSET
    at: str | Unset = UNSET
    by_name: str | Unset = UNSET
    by_agent: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        reason = self.reason

        at = self.at

        by_name = self.by_name

        by_agent = self.by_agent

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if reason is not UNSET:
            field_dict["reason"] = reason
        if at is not UNSET:
            field_dict["at"] = at
        if by_name is not UNSET:
            field_dict["byName"] = by_name
        if by_agent is not UNSET:
            field_dict["byAgent"] = by_agent

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: ClaimAnswerDraftKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_claim_answer_draft_kind(_kind)

        reason = d.pop("reason", UNSET)

        at = d.pop("at", UNSET)

        by_name = d.pop("byName", UNSET)

        by_agent = d.pop("byAgent", UNSET)

        claim_answer_draft = cls(
            kind=kind,
            reason=reason,
            at=at,
            by_name=by_name,
            by_agent=by_agent,
        )

        claim_answer_draft.additional_properties = d
        return claim_answer_draft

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
