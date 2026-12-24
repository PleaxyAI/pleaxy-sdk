from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.screening_match_closed_reason import (
    ScreeningMatchClosedReason,
    check_screening_match_closed_reason,
)
from ..models.screening_match_list import ScreeningMatchList, check_screening_match_list
from ..models.screening_match_state import (
    ScreeningMatchState,
    check_screening_match_state,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.screen_subject import ScreenSubject
    from ..models.screening_match_decided_by import ScreeningMatchDecidedBy
    from ..models.screening_match_entry import ScreeningMatchEntry


T = TypeVar("T", bound="ScreeningMatch")


@_attrs_define
class ScreeningMatch:
    """
    Attributes:
        id (str):
        entry_id (str | Unset):
        list_ (ScreeningMatchList | Unset):
        entry_name (str | Unset):
        matched_name (str | Unset):
        subject (ScreenSubject | Unset):
        score (float | Unset):
        country_mismatch (bool | Unset):
        entry (ScreeningMatchEntry | Unset):
        list_version (str | Unset):
        state (ScreeningMatchState | Unset):
        found_at (str | Unset):
        decided_at (str | Unset):
        decided_by (ScreeningMatchDecidedBy | Unset):
        reason (str | Unset):
        closed_reason (ScreeningMatchClosedReason | Unset):
    """

    id: str
    entry_id: str | Unset = UNSET
    list_: ScreeningMatchList | Unset = UNSET
    entry_name: str | Unset = UNSET
    matched_name: str | Unset = UNSET
    subject: ScreenSubject | Unset = UNSET
    score: float | Unset = UNSET
    country_mismatch: bool | Unset = UNSET
    entry: ScreeningMatchEntry | Unset = UNSET
    list_version: str | Unset = UNSET
    state: ScreeningMatchState | Unset = UNSET
    found_at: str | Unset = UNSET
    decided_at: str | Unset = UNSET
    decided_by: ScreeningMatchDecidedBy | Unset = UNSET
    reason: str | Unset = UNSET
    closed_reason: ScreeningMatchClosedReason | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        entry_id = self.entry_id

        list_: str | Unset = UNSET
        if not isinstance(self.list_, Unset):
            list_ = self.list_

        entry_name = self.entry_name

        matched_name = self.matched_name

        subject: dict[str, Any] | Unset = UNSET
        if not isinstance(self.subject, Unset):
            subject = self.subject.to_dict()

        score = self.score

        country_mismatch = self.country_mismatch

        entry: dict[str, Any] | Unset = UNSET
        if not isinstance(self.entry, Unset):
            entry = self.entry.to_dict()

        list_version = self.list_version

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        found_at = self.found_at

        decided_at = self.decided_at

        decided_by: dict[str, Any] | Unset = UNSET
        if not isinstance(self.decided_by, Unset):
            decided_by = self.decided_by.to_dict()

        reason = self.reason

        closed_reason: str | Unset = UNSET
        if not isinstance(self.closed_reason, Unset):
            closed_reason = self.closed_reason

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if entry_id is not UNSET:
            field_dict["entryId"] = entry_id
        if list_ is not UNSET:
            field_dict["list"] = list_
        if entry_name is not UNSET:
            field_dict["entryName"] = entry_name
        if matched_name is not UNSET:
            field_dict["matchedName"] = matched_name
        if subject is not UNSET:
            field_dict["subject"] = subject
        if score is not UNSET:
            field_dict["score"] = score
        if country_mismatch is not UNSET:
            field_dict["countryMismatch"] = country_mismatch
        if entry is not UNSET:
            field_dict["entry"] = entry
        if list_version is not UNSET:
            field_dict["listVersion"] = list_version
        if state is not UNSET:
            field_dict["state"] = state
        if found_at is not UNSET:
            field_dict["foundAt"] = found_at
        if decided_at is not UNSET:
            field_dict["decidedAt"] = decided_at
        if decided_by is not UNSET:
            field_dict["decidedBy"] = decided_by
        if reason is not UNSET:
            field_dict["reason"] = reason
        if closed_reason is not UNSET:
            field_dict["closedReason"] = closed_reason

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.screen_subject import ScreenSubject
        from ..models.screening_match_decided_by import ScreeningMatchDecidedBy
        from ..models.screening_match_entry import ScreeningMatchEntry

        d = dict(src_dict)
        id = d.pop("id")

        entry_id = d.pop("entryId", UNSET)

        _list_ = d.pop("list", UNSET)
        list_: ScreeningMatchList | Unset
        if isinstance(_list_, Unset):
            list_ = UNSET
        else:
            list_ = check_screening_match_list(_list_)

        entry_name = d.pop("entryName", UNSET)

        matched_name = d.pop("matchedName", UNSET)

        _subject = d.pop("subject", UNSET)
        subject: ScreenSubject | Unset
        if isinstance(_subject, Unset):
            subject = UNSET
        else:
            subject = ScreenSubject.from_dict(_subject)

        score = d.pop("score", UNSET)

        country_mismatch = d.pop("countryMismatch", UNSET)

        _entry = d.pop("entry", UNSET)
        entry: ScreeningMatchEntry | Unset
        if isinstance(_entry, Unset):
            entry = UNSET
        else:
            entry = ScreeningMatchEntry.from_dict(_entry)

        list_version = d.pop("listVersion", UNSET)

        _state = d.pop("state", UNSET)
        state: ScreeningMatchState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_screening_match_state(_state)

        found_at = d.pop("foundAt", UNSET)

        decided_at = d.pop("decidedAt", UNSET)

        _decided_by = d.pop("decidedBy", UNSET)
        decided_by: ScreeningMatchDecidedBy | Unset
        if isinstance(_decided_by, Unset):
            decided_by = UNSET
        else:
            decided_by = ScreeningMatchDecidedBy.from_dict(_decided_by)

        reason = d.pop("reason", UNSET)

        _closed_reason = d.pop("closedReason", UNSET)
        closed_reason: ScreeningMatchClosedReason | Unset
        if isinstance(_closed_reason, Unset):
            closed_reason = UNSET
        else:
            closed_reason = check_screening_match_closed_reason(_closed_reason)

        screening_match = cls(
            id=id,
            entry_id=entry_id,
            list_=list_,
            entry_name=entry_name,
            matched_name=matched_name,
            subject=subject,
            score=score,
            country_mismatch=country_mismatch,
            entry=entry,
            list_version=list_version,
            state=state,
            found_at=found_at,
            decided_at=decided_at,
            decided_by=decided_by,
            reason=reason,
            closed_reason=closed_reason,
        )

        screening_match.additional_properties = d
        return screening_match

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
