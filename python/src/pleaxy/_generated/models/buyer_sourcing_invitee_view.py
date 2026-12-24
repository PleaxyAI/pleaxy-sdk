from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.buyer_sourcing_invitee_view_state import (
    BuyerSourcingInviteeViewState,
    check_buyer_sourcing_invitee_view_state,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="BuyerSourcingInviteeView")


@_attrs_define
class BuyerSourcingInviteeView:
    """
    Attributes:
        supplier_key (str | Unset):
        supplier_connection_id (str | Unset):
        supplier_name (str | Unset):
        email (str | Unset):
        on_pleaxy (bool | Unset):
        state (BuyerSourcingInviteeViewState | Unset):
        decline_reason (str | Unset):
        invited_at (str | Unset):
        viewed_at (str | Unset):
        declined_at (str | Unset):
        submitted_at (str | Unset):
        submissions (float | Unset):
        shortlisted (bool | Unset):
    """

    supplier_key: str | Unset = UNSET
    supplier_connection_id: str | Unset = UNSET
    supplier_name: str | Unset = UNSET
    email: str | Unset = UNSET
    on_pleaxy: bool | Unset = UNSET
    state: BuyerSourcingInviteeViewState | Unset = UNSET
    decline_reason: str | Unset = UNSET
    invited_at: str | Unset = UNSET
    viewed_at: str | Unset = UNSET
    declined_at: str | Unset = UNSET
    submitted_at: str | Unset = UNSET
    submissions: float | Unset = UNSET
    shortlisted: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        supplier_key = self.supplier_key

        supplier_connection_id = self.supplier_connection_id

        supplier_name = self.supplier_name

        email = self.email

        on_pleaxy = self.on_pleaxy

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        decline_reason = self.decline_reason

        invited_at = self.invited_at

        viewed_at = self.viewed_at

        declined_at = self.declined_at

        submitted_at = self.submitted_at

        submissions = self.submissions

        shortlisted = self.shortlisted

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if supplier_key is not UNSET:
            field_dict["supplierKey"] = supplier_key
        if supplier_connection_id is not UNSET:
            field_dict["supplierConnectionId"] = supplier_connection_id
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name
        if email is not UNSET:
            field_dict["email"] = email
        if on_pleaxy is not UNSET:
            field_dict["onPleaxy"] = on_pleaxy
        if state is not UNSET:
            field_dict["state"] = state
        if decline_reason is not UNSET:
            field_dict["declineReason"] = decline_reason
        if invited_at is not UNSET:
            field_dict["invitedAt"] = invited_at
        if viewed_at is not UNSET:
            field_dict["viewedAt"] = viewed_at
        if declined_at is not UNSET:
            field_dict["declinedAt"] = declined_at
        if submitted_at is not UNSET:
            field_dict["submittedAt"] = submitted_at
        if submissions is not UNSET:
            field_dict["submissions"] = submissions
        if shortlisted is not UNSET:
            field_dict["shortlisted"] = shortlisted

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        supplier_key = d.pop("supplierKey", UNSET)

        supplier_connection_id = d.pop("supplierConnectionId", UNSET)

        supplier_name = d.pop("supplierName", UNSET)

        email = d.pop("email", UNSET)

        on_pleaxy = d.pop("onPleaxy", UNSET)

        _state = d.pop("state", UNSET)
        state: BuyerSourcingInviteeViewState | Unset
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_buyer_sourcing_invitee_view_state(_state)

        decline_reason = d.pop("declineReason", UNSET)

        invited_at = d.pop("invitedAt", UNSET)

        viewed_at = d.pop("viewedAt", UNSET)

        declined_at = d.pop("declinedAt", UNSET)

        submitted_at = d.pop("submittedAt", UNSET)

        submissions = d.pop("submissions", UNSET)

        shortlisted = d.pop("shortlisted", UNSET)

        buyer_sourcing_invitee_view = cls(
            supplier_key=supplier_key,
            supplier_connection_id=supplier_connection_id,
            supplier_name=supplier_name,
            email=email,
            on_pleaxy=on_pleaxy,
            state=state,
            decline_reason=decline_reason,
            invited_at=invited_at,
            viewed_at=viewed_at,
            declined_at=declined_at,
            submitted_at=submitted_at,
            submissions=submissions,
            shortlisted=shortlisted,
        )

        buyer_sourcing_invitee_view.additional_properties = d
        return buyer_sourcing_invitee_view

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
