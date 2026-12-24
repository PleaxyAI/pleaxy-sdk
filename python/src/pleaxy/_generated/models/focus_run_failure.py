from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.focus_run_failure_reason import (
    FocusRunFailureReason,
    check_focus_run_failure_reason,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="FocusRunFailure")


@_attrs_define
class FocusRunFailure:
    """
    Attributes:
        reason (FocusRunFailureReason | Unset):
        detail (str | Unset):
    """

    reason: FocusRunFailureReason | Unset = UNSET
    detail: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason

        detail = self.detail

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if reason is not UNSET:
            field_dict["reason"] = reason
        if detail is not UNSET:
            field_dict["detail"] = detail

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _reason = d.pop("reason", UNSET)
        reason: FocusRunFailureReason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = check_focus_run_failure_reason(_reason)

        detail = d.pop("detail", UNSET)

        focus_run_failure = cls(
            reason=reason,
            detail=detail,
        )

        focus_run_failure.additional_properties = d
        return focus_run_failure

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
