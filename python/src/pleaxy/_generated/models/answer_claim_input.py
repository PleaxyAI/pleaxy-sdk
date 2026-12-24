from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.answer_claim_input_kind import (
    AnswerClaimInputKind,
    check_answer_claim_input_kind,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="AnswerClaimInput")


@_attrs_define
class AnswerClaimInput:
    """
    Attributes:
        kind (AnswerClaimInputKind): accepted: a credit note for the amount will follow. contested: the supplier sees it
            differently.
        reason (str | Unset): contested: why, in the supplier's own words. Required then; ignored for accepted.
    """

    kind: AnswerClaimInputKind
    reason: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        kind: str = self.kind

        reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "kind": kind,
            }
        )
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        kind = check_answer_claim_input_kind(d.pop("kind"))

        reason = d.pop("reason", UNSET)

        answer_claim_input = cls(
            kind=kind,
            reason=reason,
        )

        answer_claim_input.additional_properties = d
        return answer_claim_input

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
