from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.credit_request_reply_trust import (
    CreditRequestReplyTrust,
    check_credit_request_reply_trust,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.credit_request_reply_attachments_item import (
        CreditRequestReplyAttachmentsItem,
    )


T = TypeVar("T", bound="CreditRequestReply")


@_attrs_define
class CreditRequestReply:
    """
    Attributes:
        id (str):
        at (str | Unset):
        from_ (str | Unset):
        trust (CreditRequestReplyTrust | Unset):
        text (str | Unset):
        attachments (list[CreditRequestReplyAttachmentsItem] | Unset):
    """

    id: str
    at: str | Unset = UNSET
    from_: str | Unset = UNSET
    trust: CreditRequestReplyTrust | Unset = UNSET
    text: str | Unset = UNSET
    attachments: list[CreditRequestReplyAttachmentsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        at = self.at

        from_ = self.from_

        trust: str | Unset = UNSET
        if not isinstance(self.trust, Unset):
            trust = self.trust

        text = self.text

        attachments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.attachments, Unset):
            attachments = []
            for attachments_item_data in self.attachments:
                attachments_item = attachments_item_data.to_dict()
                attachments.append(attachments_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if at is not UNSET:
            field_dict["at"] = at
        if from_ is not UNSET:
            field_dict["from"] = from_
        if trust is not UNSET:
            field_dict["trust"] = trust
        if text is not UNSET:
            field_dict["text"] = text
        if attachments is not UNSET:
            field_dict["attachments"] = attachments

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.credit_request_reply_attachments_item import (
            CreditRequestReplyAttachmentsItem,
        )

        d = dict(src_dict)
        id = d.pop("id")

        at = d.pop("at", UNSET)

        from_ = d.pop("from", UNSET)

        _trust = d.pop("trust", UNSET)
        trust: CreditRequestReplyTrust | Unset
        if isinstance(_trust, Unset):
            trust = UNSET
        else:
            trust = check_credit_request_reply_trust(_trust)

        text = d.pop("text", UNSET)

        _attachments = d.pop("attachments", UNSET)
        attachments: list[CreditRequestReplyAttachmentsItem] | Unset = UNSET
        if _attachments is not UNSET:
            attachments = []
            for attachments_item_data in _attachments:
                attachments_item = CreditRequestReplyAttachmentsItem.from_dict(
                    attachments_item_data
                )

                attachments.append(attachments_item)

        credit_request_reply = cls(
            id=id,
            at=at,
            from_=from_,
            trust=trust,
            text=text,
            attachments=attachments,
        )

        credit_request_reply.additional_properties = d
        return credit_request_reply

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
