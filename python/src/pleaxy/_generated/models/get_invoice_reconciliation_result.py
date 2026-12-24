from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.get_invoice_reconciliation_result_ucp import (
        GetInvoiceReconciliationResultUcp,
    )
    from ..models.reconciliation_result import ReconciliationResult


T = TypeVar("T", bound="GetInvoiceReconciliationResult")


@_attrs_define
class GetInvoiceReconciliationResult:
    """
    Attributes:
        ucp (GetInvoiceReconciliationResultUcp | Unset):
        reconciliation (ReconciliationResult | Unset):
    """

    ucp: GetInvoiceReconciliationResultUcp | Unset = UNSET
    reconciliation: ReconciliationResult | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        ucp: dict[str, Any] | Unset = UNSET
        if not isinstance(self.ucp, Unset):
            ucp = self.ucp.to_dict()

        reconciliation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.reconciliation, Unset):
            reconciliation = self.reconciliation.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if ucp is not UNSET:
            field_dict["ucp"] = ucp
        if reconciliation is not UNSET:
            field_dict["reconciliation"] = reconciliation

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.get_invoice_reconciliation_result_ucp import (
            GetInvoiceReconciliationResultUcp,
        )
        from ..models.reconciliation_result import ReconciliationResult

        d = dict(src_dict)
        _ucp = d.pop("ucp", UNSET)
        ucp: GetInvoiceReconciliationResultUcp | Unset
        if isinstance(_ucp, Unset):
            ucp = UNSET
        else:
            ucp = GetInvoiceReconciliationResultUcp.from_dict(_ucp)

        _reconciliation = d.pop("reconciliation", UNSET)
        reconciliation: ReconciliationResult | Unset
        if isinstance(_reconciliation, Unset):
            reconciliation = UNSET
        else:
            reconciliation = ReconciliationResult.from_dict(_reconciliation)

        get_invoice_reconciliation_result = cls(
            ucp=ucp,
            reconciliation=reconciliation,
        )

        get_invoice_reconciliation_result.additional_properties = d
        return get_invoice_reconciliation_result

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
