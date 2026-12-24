from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.supplier_bank_account_pending_change_side import (
    SupplierBankAccountPendingChangeSide,
    check_supplier_bank_account_pending_change_side,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.remittance_instructions import RemittanceInstructions


T = TypeVar("T", bound="SupplierBankAccountPendingChange")


@_attrs_define
class SupplierBankAccountPendingChange:
    """
    Attributes:
        details (RemittanceInstructions | Unset):
        invoice_id (str | Unset):
        side (SupplierBankAccountPendingChangeSide | Unset):
        at (str | Unset):
    """

    details: RemittanceInstructions | Unset = UNSET
    invoice_id: str | Unset = UNSET
    side: SupplierBankAccountPendingChangeSide | Unset = UNSET
    at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.details, Unset):
            details = self.details.to_dict()

        invoice_id = self.invoice_id

        side: str | Unset = UNSET
        if not isinstance(self.side, Unset):
            side = self.side

        at = self.at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if details is not UNSET:
            field_dict["details"] = details
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if side is not UNSET:
            field_dict["side"] = side
        if at is not UNSET:
            field_dict["at"] = at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.remittance_instructions import RemittanceInstructions

        d = dict(src_dict)
        _details = d.pop("details", UNSET)
        details: RemittanceInstructions | Unset
        if isinstance(_details, Unset):
            details = UNSET
        else:
            details = RemittanceInstructions.from_dict(_details)

        invoice_id = d.pop("invoiceId", UNSET)

        _side = d.pop("side", UNSET)
        side: SupplierBankAccountPendingChangeSide | Unset
        if isinstance(_side, Unset):
            side = UNSET
        else:
            side = check_supplier_bank_account_pending_change_side(_side)

        at = d.pop("at", UNSET)

        supplier_bank_account_pending_change = cls(
            details=details,
            invoice_id=invoice_id,
            side=side,
            at=at,
        )

        supplier_bank_account_pending_change.additional_properties = d
        return supplier_bank_account_pending_change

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
