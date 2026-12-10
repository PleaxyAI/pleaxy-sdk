from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.claim_answer_draft import ClaimAnswerDraft


T = TypeVar("T", bound="SaveInvoiceClaimDraftResult")


@_attrs_define
class SaveInvoiceClaimDraftResult:
    """
    Attributes:
        draft (Union[Unset, ClaimAnswerDraft]):
    """

    draft: Union[Unset, "ClaimAnswerDraft"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        draft: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.draft, Unset):
            draft = self.draft.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if draft is not UNSET:
            field_dict["draft"] = draft

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.claim_answer_draft import ClaimAnswerDraft

        d = src_dict.copy()
        _draft = d.pop("draft", UNSET)
        draft: Union[Unset, ClaimAnswerDraft]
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
