from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.approval_chain_status import (
    ApprovalChainStatus,
    check_approval_chain_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_chain_from_request import ApprovalChainFromRequest
    from ..models.approval_fx import ApprovalFx
    from ..models.approval_history_entry import ApprovalHistoryEntry
    from ..models.approval_routing import ApprovalRouting
    from ..models.approval_stage_group_instance import ApprovalStageGroupInstance
    from ..models.spend_limit_gate import SpendLimitGate


T = TypeVar("T", bound="ApprovalChain")


@_attrs_define
class ApprovalChain:
    """
    Attributes:
        requester (str | Unset):
        requester_employee_key (str | Unset):
        groups (list[ApprovalStageGroupInstance] | Unset):
        group_index (float | Unset):
        status (ApprovalChainStatus | Unset):
        history (list[ApprovalHistoryEntry] | Unset):
        autonomy (bool | Unset):
        routed_automatically (bool | Unset):
        spend_limit_gate (SpendLimitGate | Unset):
        excluded_employee_keys (list[str] | Unset):
        self_approved (bool | Unset):
        fx (ApprovalFx | Unset):
        from_request (ApprovalChainFromRequest | Unset):
        routing (ApprovalRouting | Unset):
    """

    requester: str | Unset = UNSET
    requester_employee_key: str | Unset = UNSET
    groups: list[ApprovalStageGroupInstance] | Unset = UNSET
    group_index: float | Unset = UNSET
    status: ApprovalChainStatus | Unset = UNSET
    history: list[ApprovalHistoryEntry] | Unset = UNSET
    autonomy: bool | Unset = UNSET
    routed_automatically: bool | Unset = UNSET
    spend_limit_gate: SpendLimitGate | Unset = UNSET
    excluded_employee_keys: list[str] | Unset = UNSET
    self_approved: bool | Unset = UNSET
    fx: ApprovalFx | Unset = UNSET
    from_request: ApprovalChainFromRequest | Unset = UNSET
    routing: ApprovalRouting | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        requester = self.requester

        requester_employee_key = self.requester_employee_key

        groups: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.groups, Unset):
            groups = []
            for groups_item_data in self.groups:
                groups_item = groups_item_data.to_dict()
                groups.append(groups_item)

        group_index = self.group_index

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        history: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.history, Unset):
            history = []
            for history_item_data in self.history:
                history_item = history_item_data.to_dict()
                history.append(history_item)

        autonomy = self.autonomy

        routed_automatically = self.routed_automatically

        spend_limit_gate: dict[str, Any] | Unset = UNSET
        if not isinstance(self.spend_limit_gate, Unset):
            spend_limit_gate = self.spend_limit_gate.to_dict()

        excluded_employee_keys: list[str] | Unset = UNSET
        if not isinstance(self.excluded_employee_keys, Unset):
            excluded_employee_keys = self.excluded_employee_keys

        self_approved = self.self_approved

        fx: dict[str, Any] | Unset = UNSET
        if not isinstance(self.fx, Unset):
            fx = self.fx.to_dict()

        from_request: dict[str, Any] | Unset = UNSET
        if not isinstance(self.from_request, Unset):
            from_request = self.from_request.to_dict()

        routing: dict[str, Any] | Unset = UNSET
        if not isinstance(self.routing, Unset):
            routing = self.routing.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if requester is not UNSET:
            field_dict["requester"] = requester
        if requester_employee_key is not UNSET:
            field_dict["requesterEmployeeKey"] = requester_employee_key
        if groups is not UNSET:
            field_dict["groups"] = groups
        if group_index is not UNSET:
            field_dict["groupIndex"] = group_index
        if status is not UNSET:
            field_dict["status"] = status
        if history is not UNSET:
            field_dict["history"] = history
        if autonomy is not UNSET:
            field_dict["autonomy"] = autonomy
        if routed_automatically is not UNSET:
            field_dict["routedAutomatically"] = routed_automatically
        if spend_limit_gate is not UNSET:
            field_dict["spendLimitGate"] = spend_limit_gate
        if excluded_employee_keys is not UNSET:
            field_dict["excludedEmployeeKeys"] = excluded_employee_keys
        if self_approved is not UNSET:
            field_dict["selfApproved"] = self_approved
        if fx is not UNSET:
            field_dict["fx"] = fx
        if from_request is not UNSET:
            field_dict["fromRequest"] = from_request
        if routing is not UNSET:
            field_dict["routing"] = routing

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_chain_from_request import ApprovalChainFromRequest
        from ..models.approval_fx import ApprovalFx
        from ..models.approval_history_entry import ApprovalHistoryEntry
        from ..models.approval_routing import ApprovalRouting
        from ..models.approval_stage_group_instance import ApprovalStageGroupInstance
        from ..models.spend_limit_gate import SpendLimitGate

        d = dict(src_dict)
        requester = d.pop("requester", UNSET)

        requester_employee_key = d.pop("requesterEmployeeKey", UNSET)

        _groups = d.pop("groups", UNSET)
        groups: list[ApprovalStageGroupInstance] | Unset = UNSET
        if _groups is not UNSET:
            groups = []
            for groups_item_data in _groups:
                groups_item = ApprovalStageGroupInstance.from_dict(groups_item_data)

                groups.append(groups_item)

        group_index = d.pop("groupIndex", UNSET)

        _status = d.pop("status", UNSET)
        status: ApprovalChainStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_approval_chain_status(_status)

        _history = d.pop("history", UNSET)
        history: list[ApprovalHistoryEntry] | Unset = UNSET
        if _history is not UNSET:
            history = []
            for history_item_data in _history:
                history_item = ApprovalHistoryEntry.from_dict(history_item_data)

                history.append(history_item)

        autonomy = d.pop("autonomy", UNSET)

        routed_automatically = d.pop("routedAutomatically", UNSET)

        _spend_limit_gate = d.pop("spendLimitGate", UNSET)
        spend_limit_gate: SpendLimitGate | Unset
        if isinstance(_spend_limit_gate, Unset):
            spend_limit_gate = UNSET
        else:
            spend_limit_gate = SpendLimitGate.from_dict(_spend_limit_gate)

        excluded_employee_keys = cast(list[str], d.pop("excludedEmployeeKeys", UNSET))

        self_approved = d.pop("selfApproved", UNSET)

        _fx = d.pop("fx", UNSET)
        fx: ApprovalFx | Unset
        if isinstance(_fx, Unset):
            fx = UNSET
        else:
            fx = ApprovalFx.from_dict(_fx)

        _from_request = d.pop("fromRequest", UNSET)
        from_request: ApprovalChainFromRequest | Unset
        if isinstance(_from_request, Unset):
            from_request = UNSET
        else:
            from_request = ApprovalChainFromRequest.from_dict(_from_request)

        _routing = d.pop("routing", UNSET)
        routing: ApprovalRouting | Unset
        if isinstance(_routing, Unset):
            routing = UNSET
        else:
            routing = ApprovalRouting.from_dict(_routing)

        approval_chain = cls(
            requester=requester,
            requester_employee_key=requester_employee_key,
            groups=groups,
            group_index=group_index,
            status=status,
            history=history,
            autonomy=autonomy,
            routed_automatically=routed_automatically,
            spend_limit_gate=spend_limit_gate,
            excluded_employee_keys=excluded_employee_keys,
            self_approved=self_approved,
            fx=fx,
            from_request=from_request,
            routing=routing,
        )

        approval_chain.additional_properties = d
        return approval_chain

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
