from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.credit_request_delivery_error import (
    CreditRequestDeliveryError,
    check_credit_request_delivery_error,
)
from ..models.credit_request_delivery_status import (
    CreditRequestDeliveryStatus,
    check_credit_request_delivery_status,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreditRequestDelivery")


@_attrs_define
class CreditRequestDelivery:
    """
    Attributes:
        status (CreditRequestDeliveryStatus | Unset):
        queued_at (str | Unset):
        by_key (str | Unset):
        by_name (str | Unset):
        attempts (float | Unset):
        last_attempt_at (str | Unset):
        email (str | Unset):
        locale (str | Unset):
        supplier_org_id (str | Unset):
        sent_at (str | Unset):
        error (CreditRequestDeliveryError | Unset):
    """

    status: CreditRequestDeliveryStatus | Unset = UNSET
    queued_at: str | Unset = UNSET
    by_key: str | Unset = UNSET
    by_name: str | Unset = UNSET
    attempts: float | Unset = UNSET
    last_attempt_at: str | Unset = UNSET
    email: str | Unset = UNSET
    locale: str | Unset = UNSET
    supplier_org_id: str | Unset = UNSET
    sent_at: str | Unset = UNSET
    error: CreditRequestDeliveryError | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        queued_at = self.queued_at

        by_key = self.by_key

        by_name = self.by_name

        attempts = self.attempts

        last_attempt_at = self.last_attempt_at

        email = self.email

        locale = self.locale

        supplier_org_id = self.supplier_org_id

        sent_at = self.sent_at

        error: str | Unset = UNSET
        if not isinstance(self.error, Unset):
            error = self.error

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if queued_at is not UNSET:
            field_dict["queuedAt"] = queued_at
        if by_key is not UNSET:
            field_dict["byKey"] = by_key
        if by_name is not UNSET:
            field_dict["byName"] = by_name
        if attempts is not UNSET:
            field_dict["attempts"] = attempts
        if last_attempt_at is not UNSET:
            field_dict["lastAttemptAt"] = last_attempt_at
        if email is not UNSET:
            field_dict["email"] = email
        if locale is not UNSET:
            field_dict["locale"] = locale
        if supplier_org_id is not UNSET:
            field_dict["supplierOrgId"] = supplier_org_id
        if sent_at is not UNSET:
            field_dict["sentAt"] = sent_at
        if error is not UNSET:
            field_dict["error"] = error

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        _status = d.pop("status", UNSET)
        status: CreditRequestDeliveryStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_credit_request_delivery_status(_status)

        queued_at = d.pop("queuedAt", UNSET)

        by_key = d.pop("byKey", UNSET)

        by_name = d.pop("byName", UNSET)

        attempts = d.pop("attempts", UNSET)

        last_attempt_at = d.pop("lastAttemptAt", UNSET)

        email = d.pop("email", UNSET)

        locale = d.pop("locale", UNSET)

        supplier_org_id = d.pop("supplierOrgId", UNSET)

        sent_at = d.pop("sentAt", UNSET)

        _error = d.pop("error", UNSET)
        error: CreditRequestDeliveryError | Unset
        if isinstance(_error, Unset):
            error = UNSET
        else:
            error = check_credit_request_delivery_error(_error)

        credit_request_delivery = cls(
            status=status,
            queued_at=queued_at,
            by_key=by_key,
            by_name=by_name,
            attempts=attempts,
            last_attempt_at=last_attempt_at,
            email=email,
            locale=locale,
            supplier_org_id=supplier_org_id,
            sent_at=sent_at,
            error=error,
        )

        credit_request_delivery.additional_properties = d
        return credit_request_delivery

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
