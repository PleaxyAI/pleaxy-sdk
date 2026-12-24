from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.feed_attempt_format import FeedAttemptFormat, check_feed_attempt_format
from ..models.feed_attempt_mode import FeedAttemptMode, check_feed_attempt_mode
from ..models.feed_attempt_outcome import FeedAttemptOutcome, check_feed_attempt_outcome
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.feed_attempt_params import FeedAttemptParams


T = TypeVar("T", bound="FeedAttempt")


@_attrs_define
class FeedAttempt:
    """
    Attributes:
        at (str | Unset):
        mode (FeedAttemptMode | Unset):
        format_ (FeedAttemptFormat | Unset):
        outcome (FeedAttemptOutcome | Unset):
        status (float | Unset):
        code (str | Unset):
        message (str | Unset):
        message_id (str | Unset):
        params (FeedAttemptParams | Unset):
        invoice_number (str | Unset):
        invoice_id (str | Unset):
        credit_note_id (str | Unset):
        key_id (str | Unset):
        cursor (str | Unset):
    """

    at: str | Unset = UNSET
    mode: FeedAttemptMode | Unset = UNSET
    format_: FeedAttemptFormat | Unset = UNSET
    outcome: FeedAttemptOutcome | Unset = UNSET
    status: float | Unset = UNSET
    code: str | Unset = UNSET
    message: str | Unset = UNSET
    message_id: str | Unset = UNSET
    params: FeedAttemptParams | Unset = UNSET
    invoice_number: str | Unset = UNSET
    invoice_id: str | Unset = UNSET
    credit_note_id: str | Unset = UNSET
    key_id: str | Unset = UNSET
    cursor: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        at = self.at

        mode: str | Unset = UNSET
        if not isinstance(self.mode, Unset):
            mode = self.mode

        format_: str | Unset = UNSET
        if not isinstance(self.format_, Unset):
            format_ = self.format_

        outcome: str | Unset = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome

        status = self.status

        code = self.code

        message = self.message

        message_id = self.message_id

        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        invoice_number = self.invoice_number

        invoice_id = self.invoice_id

        credit_note_id = self.credit_note_id

        key_id = self.key_id

        cursor = self.cursor

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if at is not UNSET:
            field_dict["at"] = at
        if mode is not UNSET:
            field_dict["mode"] = mode
        if format_ is not UNSET:
            field_dict["format"] = format_
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if status is not UNSET:
            field_dict["status"] = status
        if code is not UNSET:
            field_dict["code"] = code
        if message is not UNSET:
            field_dict["message"] = message
        if message_id is not UNSET:
            field_dict["messageId"] = message_id
        if params is not UNSET:
            field_dict["params"] = params
        if invoice_number is not UNSET:
            field_dict["invoiceNumber"] = invoice_number
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if credit_note_id is not UNSET:
            field_dict["creditNoteId"] = credit_note_id
        if key_id is not UNSET:
            field_dict["keyId"] = key_id
        if cursor is not UNSET:
            field_dict["cursor"] = cursor

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.feed_attempt_params import FeedAttemptParams

        d = dict(src_dict)
        at = d.pop("at", UNSET)

        _mode = d.pop("mode", UNSET)
        mode: FeedAttemptMode | Unset
        if isinstance(_mode, Unset):
            mode = UNSET
        else:
            mode = check_feed_attempt_mode(_mode)

        _format_ = d.pop("format", UNSET)
        format_: FeedAttemptFormat | Unset
        if isinstance(_format_, Unset):
            format_ = UNSET
        else:
            format_ = check_feed_attempt_format(_format_)

        _outcome = d.pop("outcome", UNSET)
        outcome: FeedAttemptOutcome | Unset
        if isinstance(_outcome, Unset):
            outcome = UNSET
        else:
            outcome = check_feed_attempt_outcome(_outcome)

        status = d.pop("status", UNSET)

        code = d.pop("code", UNSET)

        message = d.pop("message", UNSET)

        message_id = d.pop("messageId", UNSET)

        _params = d.pop("params", UNSET)
        params: FeedAttemptParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = FeedAttemptParams.from_dict(_params)

        invoice_number = d.pop("invoiceNumber", UNSET)

        invoice_id = d.pop("invoiceId", UNSET)

        credit_note_id = d.pop("creditNoteId", UNSET)

        key_id = d.pop("keyId", UNSET)

        cursor = d.pop("cursor", UNSET)

        feed_attempt = cls(
            at=at,
            mode=mode,
            format_=format_,
            outcome=outcome,
            status=status,
            code=code,
            message=message,
            message_id=message_id,
            params=params,
            invoice_number=invoice_number,
            invoice_id=invoice_id,
            credit_note_id=credit_note_id,
            key_id=key_id,
            cursor=cursor,
        )

        feed_attempt.additional_properties = d
        return feed_attempt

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
