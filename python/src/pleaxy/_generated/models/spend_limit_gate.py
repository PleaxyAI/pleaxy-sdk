from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_fx import ApprovalFx
    from ..models.spend_limit_breach import SpendLimitBreach


T = TypeVar("T", bound="SpendLimitGate")


@_attrs_define
class SpendLimitGate:
    """
    Attributes:
        employee_key (str | Unset):
        employee_name (str | Unset):
        limit_amount (float | Unset):
        amount (float | Unset):
        currency (str | Unset):
        limit_currency (str | Unset):
        fx (ApprovalFx | Unset):
        approver_employee_key (str | Unset):
        approver_name (str | Unset):
        merged_into_existing_stage (bool | Unset):
        exceeded (list[SpendLimitBreach] | Unset):
        satisfied_by_employee_key (str | Unset):
        satisfied_by_name (str | Unset):
        gated_at (str | Unset):
        satisfied_at (str | Unset):
        satisfied_amount (float | Unset):
    """

    employee_key: str | Unset = UNSET
    employee_name: str | Unset = UNSET
    limit_amount: float | Unset = UNSET
    amount: float | Unset = UNSET
    currency: str | Unset = UNSET
    limit_currency: str | Unset = UNSET
    fx: ApprovalFx | Unset = UNSET
    approver_employee_key: str | Unset = UNSET
    approver_name: str | Unset = UNSET
    merged_into_existing_stage: bool | Unset = UNSET
    exceeded: list[SpendLimitBreach] | Unset = UNSET
    satisfied_by_employee_key: str | Unset = UNSET
    satisfied_by_name: str | Unset = UNSET
    gated_at: str | Unset = UNSET
    satisfied_at: str | Unset = UNSET
    satisfied_amount: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        employee_key = self.employee_key

        employee_name = self.employee_name

        limit_amount = self.limit_amount

        amount = self.amount

        currency = self.currency

        limit_currency = self.limit_currency

        fx: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fx, Unset):
            fx = self.fx.to_dict()

        approver_employee_key = self.approver_employee_key

        approver_name = self.approver_name

        merged_into_existing_stage = self.merged_into_existing_stage

        exceeded: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.exceeded, Unset):
            exceeded = []
            for exceeded_item_data in self.exceeded:
                exceeded_item = exceeded_item_data.to_dict()
                exceeded.append(exceeded_item)

        satisfied_by_employee_key = self.satisfied_by_employee_key

        satisfied_by_name = self.satisfied_by_name

        gated_at = self.gated_at

        satisfied_at = self.satisfied_at

        satisfied_amount = self.satisfied_amount

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if employee_key is not UNSET:
            field_dict["employeeKey"] = employee_key
        if employee_name is not UNSET:
            field_dict["employeeName"] = employee_name
        if limit_amount is not UNSET:
            field_dict["limitAmount"] = limit_amount
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if limit_currency is not UNSET:
            field_dict["limitCurrency"] = limit_currency
        if fx is not UNSET:
            field_dict["fx"] = fx
        if approver_employee_key is not UNSET:
            field_dict["approverEmployeeKey"] = approver_employee_key
        if approver_name is not UNSET:
            field_dict["approverName"] = approver_name
        if merged_into_existing_stage is not UNSET:
            field_dict["mergedIntoExistingStage"] = merged_into_existing_stage
        if exceeded is not UNSET:
            field_dict["exceeded"] = exceeded
        if satisfied_by_employee_key is not UNSET:
            field_dict["satisfiedByEmployeeKey"] = satisfied_by_employee_key
        if satisfied_by_name is not UNSET:
            field_dict["satisfiedByName"] = satisfied_by_name
        if gated_at is not UNSET:
            field_dict["gatedAt"] = gated_at
        if satisfied_at is not UNSET:
            field_dict["satisfiedAt"] = satisfied_at
        if satisfied_amount is not UNSET:
            field_dict["satisfiedAmount"] = satisfied_amount

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_fx import ApprovalFx
        from ..models.spend_limit_breach import SpendLimitBreach

        d = dict(src_dict)
        employee_key = d.pop("employeeKey", UNSET)

        employee_name = d.pop("employeeName", UNSET)

        limit_amount = d.pop("limitAmount", UNSET)

        amount = d.pop("amount", UNSET)

        currency = d.pop("currency", UNSET)

        limit_currency = d.pop("limitCurrency", UNSET)

        _fx = d.pop("fx", UNSET)
        fx: ApprovalFx | Unset
        if isinstance(_fx, Unset):
            fx = UNSET
        else:
            fx = ApprovalFx.from_dict(_fx)

        approver_employee_key = d.pop("approverEmployeeKey", UNSET)

        approver_name = d.pop("approverName", UNSET)

        merged_into_existing_stage = d.pop("mergedIntoExistingStage", UNSET)

        _exceeded = d.pop("exceeded", UNSET)
        exceeded: list[SpendLimitBreach] | Unset = UNSET
        if _exceeded is not UNSET:
            exceeded = []
            for exceeded_item_data in _exceeded:
                exceeded_item = SpendLimitBreach.from_dict(exceeded_item_data)

                exceeded.append(exceeded_item)

        satisfied_by_employee_key = d.pop("satisfiedByEmployeeKey", UNSET)

        satisfied_by_name = d.pop("satisfiedByName", UNSET)

        gated_at = d.pop("gatedAt", UNSET)

        satisfied_at = d.pop("satisfiedAt", UNSET)

        satisfied_amount = d.pop("satisfiedAmount", UNSET)

        spend_limit_gate = cls(
            employee_key=employee_key,
            employee_name=employee_name,
            limit_amount=limit_amount,
            amount=amount,
            currency=currency,
            limit_currency=limit_currency,
            fx=fx,
            approver_employee_key=approver_employee_key,
            approver_name=approver_name,
            merged_into_existing_stage=merged_into_existing_stage,
            exceeded=exceeded,
            satisfied_by_employee_key=satisfied_by_employee_key,
            satisfied_by_name=satisfied_by_name,
            gated_at=gated_at,
            satisfied_at=satisfied_at,
            satisfied_amount=satisfied_amount,
        )

        spend_limit_gate.additional_properties = d
        return spend_limit_gate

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
