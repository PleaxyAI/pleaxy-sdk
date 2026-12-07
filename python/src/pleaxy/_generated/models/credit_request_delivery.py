from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
        status (Union[Unset, CreditRequestDeliveryStatus]):
        queued_at (Union[Unset, str]):
        by_key (Union[Unset, str]):
        by_name (Union[Unset, str]):
        attempts (Union[Unset, float]):
        last_attempt_at (Union[Unset, str]):
        email (Union[Unset, str]):
        locale (Union[Unset, str]):
        supplier_org_id (Union[Unset, str]):
        sent_at (Union[Unset, str]):
        error (Union[Unset, CreditRequestDeliveryError]):
    """

    status: Union[Unset, CreditRequestDeliveryStatus] = UNSET
    queued_at: Union[Unset, str] = UNSET
    by_key: Union[Unset, str] = UNSET
    by_name: Union[Unset, str] = UNSET
    attempts: Union[Unset, float] = UNSET
    last_attempt_at: Union[Unset, str] = UNSET
    email: Union[Unset, str] = UNSET
    locale: Union[Unset, str] = UNSET
    supplier_org_id: Union[Unset, str] = UNSET
    sent_at: Union[Unset, str] = UNSET
    error: Union[Unset, CreditRequestDeliveryError] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        status: Union[Unset, str] = UNSET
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

        error: Union[Unset, str] = UNSET
        if not isinstance(self.error, Unset):
            error = self.error

        field_dict: Dict[str, Any] = {}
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
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        _status = d.pop("status", UNSET)
        status: Union[Unset, CreditRequestDeliveryStatus]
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
        error: Union[Unset, CreditRequestDeliveryError]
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
