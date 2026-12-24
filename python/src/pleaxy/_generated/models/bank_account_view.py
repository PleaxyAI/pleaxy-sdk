from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.bank_account_view_status import (
    BankAccountViewStatus,
    check_bank_account_view_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.bank_account_view_learned_from import BankAccountViewLearnedFrom
    from ..models.bank_account_view_pending_change import BankAccountViewPendingChange
    from ..models.bank_account_view_reveals_item import BankAccountViewRevealsItem
    from ..models.remittance_instructions import RemittanceInstructions
    from ..models.supplier_bank_account_approval import SupplierBankAccountApproval
    from ..models.supplier_bank_account_history_entry import (
        SupplierBankAccountHistoryEntry,
    )


T = TypeVar("T", bound="BankAccountView")


@_attrs_define
class BankAccountView:
    """
    Attributes:
        id (str):
        supplier_key (str | Unset):
        lane_key (str | Unset):
        payee_name (str | Unset):
        currency (str | Unset):
        details (RemittanceInstructions | Unset):
        status (BankAccountViewStatus | Unset):
        learned_from (BankAccountViewLearnedFrom | Unset):
        approval (SupplierBankAccountApproval | Unset):
        pending_change (BankAccountViewPendingChange | Unset):
        history (list[SupplierBankAccountHistoryEntry] | Unset):
        reveals (list[BankAccountViewRevealsItem] | Unset):
        version (float | Unset):
        created_at (str | Unset):
        updated_at (str | Unset):
        connection_id (str | Unset):
        supplier_name (str | Unset):
    """

    id: str
    supplier_key: str | Unset = UNSET
    lane_key: str | Unset = UNSET
    payee_name: str | Unset = UNSET
    currency: str | Unset = UNSET
    details: RemittanceInstructions | Unset = UNSET
    status: BankAccountViewStatus | Unset = UNSET
    learned_from: BankAccountViewLearnedFrom | Unset = UNSET
    approval: SupplierBankAccountApproval | Unset = UNSET
    pending_change: BankAccountViewPendingChange | Unset = UNSET
    history: list[SupplierBankAccountHistoryEntry] | Unset = UNSET
    reveals: list[BankAccountViewRevealsItem] | Unset = UNSET
    version: float | Unset = UNSET
    created_at: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    connection_id: str | Unset = UNSET
    supplier_name: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        supplier_key = self.supplier_key

        lane_key = self.lane_key

        payee_name = self.payee_name

        currency = self.currency

        details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details.to_dict()

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        learned_from: dict[str, Any] | Unset = UNSET
        if not isinstance(self.learned_from, Unset):
            learned_from = self.learned_from.to_dict()

        approval: dict[str, Any] | Unset = UNSET
        if not isinstance(self.approval, Unset):
            approval = self.approval.to_dict()

        pending_change: dict[str, Any] | Unset = UNSET
        if not isinstance(self.pending_change, Unset):
            pending_change = self.pending_change.to_dict()

        history: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.history, Unset):
            history = []
            for history_item_data in self.history:
                history_item = history_item_data.to_dict()
                history.append(history_item)

        reveals: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.reveals, Unset):
            reveals = []
            for reveals_item_data in self.reveals:
                reveals_item = reveals_item_data.to_dict()
                reveals.append(reveals_item)

        version = self.version

        created_at = self.created_at

        updated_at = self.updated_at

        connection_id = self.connection_id

        supplier_name = self.supplier_name

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if supplier_key is not UNSET:
            field_dict["supplierKey"] = supplier_key
        if lane_key is not UNSET:
            field_dict["laneKey"] = lane_key
        if payee_name is not UNSET:
            field_dict["payeeName"] = payee_name
        if currency is not UNSET:
            field_dict["currency"] = currency
        if details is not UNSET:
            field_dict["details"] = details
        if status is not UNSET:
            field_dict["status"] = status
        if learned_from is not UNSET:
            field_dict["learnedFrom"] = learned_from
        if approval is not UNSET:
            field_dict["approval"] = approval
        if pending_change is not UNSET:
            field_dict["pendingChange"] = pending_change
        if history is not UNSET:
            field_dict["history"] = history
        if reveals is not UNSET:
            field_dict["reveals"] = reveals
        if version is not UNSET:
            field_dict["version"] = version
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if connection_id is not UNSET:
            field_dict["connectionId"] = connection_id
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.bank_account_view_learned_from import BankAccountViewLearnedFrom
        from ..models.bank_account_view_pending_change import (
            BankAccountViewPendingChange,
        )
        from ..models.bank_account_view_reveals_item import BankAccountViewRevealsItem
        from ..models.remittance_instructions import RemittanceInstructions
        from ..models.supplier_bank_account_approval import SupplierBankAccountApproval
        from ..models.supplier_bank_account_history_entry import (
            SupplierBankAccountHistoryEntry,
        )

        d = dict(src_dict)
        id = d.pop("id")

        supplier_key = d.pop("supplierKey", UNSET)

        lane_key = d.pop("laneKey", UNSET)

        payee_name = d.pop("payeeName", UNSET)

        currency = d.pop("currency", UNSET)

        _details = d.pop("details", UNSET)
        details: RemittanceInstructions | Unset
        if isinstance(_details, Unset):
            details = UNSET
        else:
            details = RemittanceInstructions.from_dict(_details)

        _status = d.pop("status", UNSET)
        status: BankAccountViewStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_bank_account_view_status(_status)

        _learned_from = d.pop("learnedFrom", UNSET)
        learned_from: BankAccountViewLearnedFrom | Unset
        if isinstance(_learned_from, Unset):
            learned_from = UNSET
        else:
            learned_from = BankAccountViewLearnedFrom.from_dict(_learned_from)

        _approval = d.pop("approval", UNSET)
        approval: SupplierBankAccountApproval | Unset
        if isinstance(_approval, Unset):
            approval = UNSET
        else:
            approval = SupplierBankAccountApproval.from_dict(_approval)

        _pending_change = d.pop("pendingChange", UNSET)
        pending_change: BankAccountViewPendingChange | Unset
        if isinstance(_pending_change, Unset):
            pending_change = UNSET
        else:
            pending_change = BankAccountViewPendingChange.from_dict(_pending_change)

        _history = d.pop("history", UNSET)
        history: list[SupplierBankAccountHistoryEntry] | Unset = UNSET
        if _history is not UNSET:
            history = []
            for history_item_data in _history:
                history_item = SupplierBankAccountHistoryEntry.from_dict(
                    history_item_data
                )

                history.append(history_item)

        _reveals = d.pop("reveals", UNSET)
        reveals: list[BankAccountViewRevealsItem] | Unset = UNSET
        if _reveals is not UNSET:
            reveals = []
            for reveals_item_data in _reveals:
                reveals_item = BankAccountViewRevealsItem.from_dict(reveals_item_data)

                reveals.append(reveals_item)

        version = d.pop("version", UNSET)

        created_at = d.pop("createdAt", UNSET)

        updated_at = d.pop("updatedAt", UNSET)

        connection_id = d.pop("connectionId", UNSET)

        supplier_name = d.pop("supplierName", UNSET)

        bank_account_view = cls(
            id=id,
            supplier_key=supplier_key,
            lane_key=lane_key,
            payee_name=payee_name,
            currency=currency,
            details=details,
            status=status,
            learned_from=learned_from,
            approval=approval,
            pending_change=pending_change,
            history=history,
            reveals=reveals,
            version=version,
            created_at=created_at,
            updated_at=updated_at,
            connection_id=connection_id,
            supplier_name=supplier_name,
        )

        bank_account_view.additional_properties = d
        return bank_account_view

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
