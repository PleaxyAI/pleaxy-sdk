from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.cloud_connection_billing_finalized_invoice_source import (
    CloudConnectionBillingFinalizedInvoiceSource,
    check_cloud_connection_billing_finalized_invoice_source,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.cloud_connection_billing_finalized_invoice_adjustments_item import (
        CloudConnectionBillingFinalizedInvoiceAdjustmentsItem,
    )
    from ..models.cloud_usage_line import CloudUsageLine


T = TypeVar("T", bound="CloudConnectionBillingFinalizedInvoice")


@_attrs_define
class CloudConnectionBillingFinalizedInvoice:
    """
    Attributes:
        period_label (str | Unset):
        total_amount (float | Unset):
        as_of (str | Unset):
        currency (str | Unset):
        source (CloudConnectionBillingFinalizedInvoiceSource | Unset):
        amount_payable (float | Unset):
        adjustments (list[CloudConnectionBillingFinalizedInvoiceAdjustmentsItem] | Unset):
        lines (list[CloudUsageLine] | Unset):
    """

    period_label: str | Unset = UNSET
    total_amount: float | Unset = UNSET
    as_of: str | Unset = UNSET
    currency: str | Unset = UNSET
    source: CloudConnectionBillingFinalizedInvoiceSource | Unset = UNSET
    amount_payable: float | Unset = UNSET
    adjustments: list[CloudConnectionBillingFinalizedInvoiceAdjustmentsItem] | Unset = (
        UNSET
    )
    lines: list[CloudUsageLine] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period_label = self.period_label

        total_amount = self.total_amount

        as_of = self.as_of

        currency = self.currency

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        amount_payable = self.amount_payable

        adjustments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.adjustments, Unset):
            adjustments = []
            for adjustments_item_data in self.adjustments:
                adjustments_item = adjustments_item_data.to_dict()
                adjustments.append(adjustments_item)

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if period_label is not UNSET:
            field_dict["periodLabel"] = period_label
        if total_amount is not UNSET:
            field_dict["totalAmount"] = total_amount
        if as_of is not UNSET:
            field_dict["asOf"] = as_of
        if currency is not UNSET:
            field_dict["currency"] = currency
        if source is not UNSET:
            field_dict["source"] = source
        if amount_payable is not UNSET:
            field_dict["amountPayable"] = amount_payable
        if adjustments is not UNSET:
            field_dict["adjustments"] = adjustments
        if lines is not UNSET:
            field_dict["lines"] = lines

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.cloud_connection_billing_finalized_invoice_adjustments_item import (
            CloudConnectionBillingFinalizedInvoiceAdjustmentsItem,
        )
        from ..models.cloud_usage_line import CloudUsageLine

        d = dict(src_dict)
        period_label = d.pop("periodLabel", UNSET)

        total_amount = d.pop("totalAmount", UNSET)

        as_of = d.pop("asOf", UNSET)

        currency = d.pop("currency", UNSET)

        _source = d.pop("source", UNSET)
        source: CloudConnectionBillingFinalizedInvoiceSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_cloud_connection_billing_finalized_invoice_source(_source)

        amount_payable = d.pop("amountPayable", UNSET)

        _adjustments = d.pop("adjustments", UNSET)
        adjustments: (
            list[CloudConnectionBillingFinalizedInvoiceAdjustmentsItem] | Unset
        ) = UNSET
        if _adjustments is not UNSET:
            adjustments = []
            for adjustments_item_data in _adjustments:
                adjustments_item = (
                    CloudConnectionBillingFinalizedInvoiceAdjustmentsItem.from_dict(
                        adjustments_item_data
                    )
                )

                adjustments.append(adjustments_item)

        _lines = d.pop("lines", UNSET)
        lines: list[CloudUsageLine] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = CloudUsageLine.from_dict(lines_item_data)

                lines.append(lines_item)

        cloud_connection_billing_finalized_invoice = cls(
            period_label=period_label,
            total_amount=total_amount,
            as_of=as_of,
            currency=currency,
            source=source,
            amount_payable=amount_payable,
            adjustments=adjustments,
            lines=lines,
        )

        cloud_connection_billing_finalized_invoice.additional_properties = d
        return cloud_connection_billing_finalized_invoice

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
