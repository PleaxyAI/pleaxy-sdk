from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.claim_answer_draft import ClaimAnswerDraft


T = TypeVar("T", bound="SaveInvoiceClaimDraftResult")


@_attrs_define
class SaveInvoiceClaimDraftResult:
    """
    Attributes:
        draft (ClaimAnswerDraft | Unset):
    """

    draft: ClaimAnswerDraft | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        draft: dict[str, Any] | Unset = UNSET
        if not isinstance(self.draft, Unset):
            draft = self.draft.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if draft is not UNSET:
            field_dict["draft"] = draft

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.claim_answer_draft import ClaimAnswerDraft

        d = dict(src_dict)
        _draft = d.pop("draft", UNSET)
        draft: ClaimAnswerDraft | Unset
        if isinstance(_draft, Unset):
            draft = UNSET
        else:
            draft = ClaimAnswerDraft.from_dict(_draft)

        save_invoice_claim_draft_result = cls(
            draft=draft,
        )

        save_invoice_claim_draft_result.additional_properties = d
        return save_invoice_claim_draft_result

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
