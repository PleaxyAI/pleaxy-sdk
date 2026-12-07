from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
        action (Union[Unset, CreditRequestHistoryEntryAction]):
        at (Union[Unset, str]):
        by_key (Union[Unset, str]):
        by_name (Union[Unset, str]):
        credit_note_id (Union[Unset, str]):
        credit_note_status (Union[Unset, CreditRequestHistoryEntryCreditNoteStatus]):
        outcome (Union[Unset, CreditRequestHistoryEntryOutcome]):
        count (Union[Unset, float]):
        via (Union[Unset, CreditRequestHistoryEntryVia]):
        answer (Union[Unset, CreditRequestHistoryEntryAnswer]):
        reason (Union[Unset, CreditRequestHistoryEntryReason]):
    """

    action: Union[Unset, CreditRequestHistoryEntryAction] = UNSET
    at: Union[Unset, str] = UNSET
    by_key: Union[Unset, str] = UNSET
    by_name: Union[Unset, str] = UNSET
    credit_note_id: Union[Unset, str] = UNSET
    credit_note_status: Union[Unset, CreditRequestHistoryEntryCreditNoteStatus] = UNSET
    outcome: Union[Unset, CreditRequestHistoryEntryOutcome] = UNSET
    count: Union[Unset, float] = UNSET
    via: Union[Unset, CreditRequestHistoryEntryVia] = UNSET
    answer: Union[Unset, CreditRequestHistoryEntryAnswer] = UNSET
    reason: Union[Unset, CreditRequestHistoryEntryReason] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        action: Union[Unset, str] = UNSET
        if not isinstance(self.action, Unset):
            action = self.action

        at = self.at

        by_key = self.by_key

        by_name = self.by_name

        credit_note_id = self.credit_note_id

        credit_note_status: Union[Unset, str] = UNSET
        if not isinstance(self.credit_note_status, Unset):
            credit_note_status = self.credit_note_status

        outcome: Union[Unset, str] = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome

        count = self.count

        via: Union[Unset, str] = UNSET
        if not isinstance(self.via, Unset):
            via = self.via

        answer: Union[Unset, str] = UNSET
        if not isinstance(self.answer, Unset):
            answer = self.answer

        reason: Union[Unset, str] = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason

        field_dict: Dict[str, Any] = {}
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
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        _action = d.pop("action", UNSET)
        action: Union[Unset, CreditRequestHistoryEntryAction]
        if isinstance(_action, Unset):
            action = UNSET
        else:
            action = check_credit_request_history_entry_action(_action)

        at = d.pop("at", UNSET)

        by_key = d.pop("byKey", UNSET)

        by_name = d.pop("byName", UNSET)

        credit_note_id = d.pop("creditNoteId", UNSET)

        _credit_note_status = d.pop("creditNoteStatus", UNSET)
        credit_note_status: Union[Unset, CreditRequestHistoryEntryCreditNoteStatus]
        if isinstance(_credit_note_status, Unset):
            credit_note_status = UNSET
        else:
            credit_note_status = check_credit_request_history_entry_credit_note_status(
                _credit_note_status
            )

        _outcome = d.pop("outcome", UNSET)
        outcome: Union[Unset, CreditRequestHistoryEntryOutcome]
        if isinstance(_outcome, Unset):
            outcome = UNSET
        else:
            outcome = check_credit_request_history_entry_outcome(_outcome)

        count = d.pop("count", UNSET)

        _via = d.pop("via", UNSET)
        via: Union[Unset, CreditRequestHistoryEntryVia]
        if isinstance(_via, Unset):
            via = UNSET
        else:
            via = check_credit_request_history_entry_via(_via)

        _answer = d.pop("answer", UNSET)
        answer: Union[Unset, CreditRequestHistoryEntryAnswer]
        if isinstance(_answer, Unset):
            answer = UNSET
        else:
            answer = check_credit_request_history_entry_answer(_answer)

        _reason = d.pop("reason", UNSET)
        reason: Union[Unset, CreditRequestHistoryEntryReason]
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
