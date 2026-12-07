from typing import Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.credit_request_answer_kind import (
    CreditRequestAnswerKind,
    check_credit_request_answer_kind,
)
from ..models.credit_request_answer_via import (
    CreditRequestAnswerVia,
    check_credit_request_answer_via,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="CreditRequestAnswer")


@_attrs_define
class CreditRequestAnswer:
    """
    Attributes:
        kind (Union[Unset, CreditRequestAnswerKind]):
        at (Union[Unset, str]):
        reason (Union[Unset, str]):
        via (Union[Unset, CreditRequestAnswerVia]):
        by_name (Union[Unset, str]):
        by_email (Union[Unset, str]):
    """

    kind: Union[Unset, CreditRequestAnswerKind] = UNSET
    at: Union[Unset, str] = UNSET
    reason: Union[Unset, str] = UNSET
    via: Union[Unset, CreditRequestAnswerVia] = UNSET
    by_name: Union[Unset, str] = UNSET
    by_email: Union[Unset, str] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        kind: Union[Unset, str] = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        at = self.at

        reason = self.reason

        via: Union[Unset, str] = UNSET
        if not isinstance(self.via, Unset):
            via = self.via

        by_name = self.by_name

        by_email = self.by_email

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if at is not UNSET:
            field_dict["at"] = at
        if reason is not UNSET:
            field_dict["reason"] = reason
        if via is not UNSET:
            field_dict["via"] = via
        if by_name is not UNSET:
            field_dict["byName"] = by_name
        if by_email is not UNSET:
            field_dict["byEmail"] = by_email

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        d = src_dict.copy()
        _kind = d.pop("kind", UNSET)
        kind: Union[Unset, CreditRequestAnswerKind]
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_credit_request_answer_kind(_kind)

        at = d.pop("at", UNSET)

        reason = d.pop("reason", UNSET)

        _via = d.pop("via", UNSET)
        via: Union[Unset, CreditRequestAnswerVia]
        if isinstance(_via, Unset):
            via = UNSET
        else:
            via = check_credit_request_answer_via(_via)

        by_name = d.pop("byName", UNSET)

        by_email = d.pop("byEmail", UNSET)

        credit_request_answer = cls(
            kind=kind,
            at=at,
            reason=reason,
            via=via,
            by_name=by_name,
            by_email=by_email,
        )

        credit_request_answer.additional_properties = d
        return credit_request_answer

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
