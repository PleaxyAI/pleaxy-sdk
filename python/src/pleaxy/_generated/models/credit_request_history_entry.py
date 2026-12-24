from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.credit_request_history_entry_action import (
    CreditRequestHistoryEntryAction,
    check_credit_request_history_entry_action,
)
from ..models.credit_request_history_entry_answer import (
    CreditRequestHistoryEntryAnswer,
    check_credit_request_history_entry_answer,
)
from ..models.credit_request_history_entry_credit_note_status import (
    CreditRequestHistoryEntryCreditNoteStatus,
    check_credit_request_history_entry_credit_note_status,
)
from ..models.credit_request_history_entry_outcome import (
    CreditRequestHistoryEntryOutcome,
    check_credit_request_history_entry_outcome,
)
from ..models.credit_request_history_entry_reason import (
    CreditRequestHistoryEntryReason,
    check_credit_request_history_entry_reason,
)
from ..models.credit_request_history_entry_via import (
    CreditRequestHistoryEntryVia,
    check_credit_request_history_entry_via,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreditRequestHistoryEntry")


@_attrs_define
class CreditRequestHistoryEntry:
    """
    Attributes:
        action (CreditRequestHistoryEntryAction | Unset):
        at (str | Unset):
        by_key (str | Unset):
        by_name (str | Unset):
        credit_note_id (str | Unset):
        credit_note_status (CreditRequestHistoryEntryCreditNoteStatus | Unset):
        outcome (CreditRequestHistoryEntryOutcome | Unset):
        count (float | Unset):
        via (CreditRequestHistoryEntryVia | Unset):
        answer (CreditRequestHistoryEntryAnswer | Unset):
        reason (CreditRequestHistoryEntryReason | Unset):
    """

    action: CreditRequestHistoryEntryAction | Unset = UNSET
    at: str | Unset = UNSET
    by_key: str | Unset = UNSET
    by_name: str | Unset = UNSET
    credit_note_id: str | Unset = UNSET
    credit_note_status: CreditRequestHistoryEntryCreditNoteStatus | Unset = UNSET
    outcome: CreditRequestHistoryEntryOutcome | Unset = UNSET
    count: float | Unset = UNSET
    via: CreditRequestHistoryEntryVia | Unset = UNSET
    answer: CreditRequestHistoryEntryAnswer | Unset = UNSET
    reason: CreditRequestHistoryEntryReason | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        action: str | Unset = UNSET
        if not isinstance(self.action, Unset):
            action = self.action

        at = self.at

        by_key = self.by_key

        by_name = self.by_name

        credit_note_id = self.credit_note_id

        credit_note_status: str | Unset = UNSET
        if not isinstance(self.credit_note_status, Unset):
            credit_note_status = self.credit_note_status

        outcome: str | Unset = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome

        count = self.count

        via: str | Unset = UNSET
        if not isinstance(self.via, Unset):
            via = self.via

        answer: str | Unset = UNSET
        if not isinstance(self.answer, Unset):
            answer = self.answer

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if action is not UNSET:
            field_dict["action"] = action
        if at is not UNSET:
            field_dict["at"] = at
        if by_key is not UNSET:
            field_dict["byKey"] = by_key
        if by_name is not UNSET:
            field_dict["byName"] = by_name
        if credit_note_id is not UNSET:
            field_dict["creditNoteId"] = credit_note_id
        if credit_note_status is not UNSET:
            field_dict["creditNoteStatus"] = credit_note_status
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if count is not UNSET:
            field_dict["count"] = count
        if via is not UNSET:
            field_dict["via"] = via
        if answer is not UNSET:
            field_dict["answer"] = answer
        if reason is not UNSET:
            field_dict["reason"] = reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _action = d.pop("action", UNSET)
        action: CreditRequestHistoryEntryAction | Unset
        if isinstance(_action, Unset):
            action = UNSET
        else:
            action = check_credit_request_history_entry_action(_action)

        at = d.pop("at", UNSET)

        by_key = d.pop("byKey", UNSET)

        by_name = d.pop("byName", UNSET)

        credit_note_id = d.pop("creditNoteId", UNSET)

        _credit_note_status = d.pop("creditNoteStatus", UNSET)
        credit_note_status: CreditRequestHistoryEntryCreditNoteStatus | Unset
        if isinstance(_credit_note_status, Unset):
            credit_note_status = UNSET
        else:
            credit_note_status = check_credit_request_history_entry_credit_note_status(
                _credit_note_status
            )

        _outcome = d.pop("outcome", UNSET)
        outcome: CreditRequestHistoryEntryOutcome | Unset
        if isinstance(_outcome, Unset):
            outcome = UNSET
        else:
            outcome = check_credit_request_history_entry_outcome(_outcome)

        count = d.pop("count", UNSET)

        _via = d.pop("via", UNSET)
        via: CreditRequestHistoryEntryVia | Unset
        if isinstance(_via, Unset):
            via = UNSET
        else:
            via = check_credit_request_history_entry_via(_via)

        _answer = d.pop("answer", UNSET)
        answer: CreditRequestHistoryEntryAnswer | Unset
        if isinstance(_answer, Unset):
            answer = UNSET
        else:
            answer = check_credit_request_history_entry_answer(_answer)

        _reason = d.pop("reason", UNSET)
        reason: CreditRequestHistoryEntryReason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = check_credit_request_history_entry_reason(_reason)

        credit_request_history_entry = cls(
            action=action,
            at=at,
            by_key=by_key,
            by_name=by_name,
            credit_note_id=credit_note_id,
            credit_note_status=credit_note_status,
            outcome=outcome,
            count=count,
            via=via,
            answer=answer,
            reason=reason,
        )

        credit_request_history_entry.additional_properties = d
        return credit_request_history_entry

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
