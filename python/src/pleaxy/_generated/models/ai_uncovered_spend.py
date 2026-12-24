from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.ai_uncovered_spend_invoicer import (
    AiUncoveredSpendInvoicer,
    check_ai_uncovered_spend_invoicer,
)
from ..models.ai_uncovered_spend_reason import (
    AiUncoveredSpendReason,
    check_ai_uncovered_spend_reason,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="AiUncoveredSpend")


@_attrs_define
class AiUncoveredSpend:
    """
    Attributes:
        invoicer_id (str | Unset):
        invoicer (AiUncoveredSpendInvoicer | Unset):
        label (str | Unset):
        currency (str | Unset):
        month_to_date (float | Unset):
        forecast (float | Unset):
        covered (float | Unset):
        gap (float | Unset):
        reason (AiUncoveredSpendReason | Unset):
        po_ids (list[str] | Unset):
        draft_po_ids (list[str] | Unset):
        pending_po_ids (list[str] | Unset):
    """

    invoicer_id: str | Unset = UNSET
    invoicer: AiUncoveredSpendInvoicer | Unset = UNSET
    label: str | Unset = UNSET
    currency: str | Unset = UNSET
    month_to_date: float | Unset = UNSET
    forecast: float | Unset = UNSET
    covered: float | Unset = UNSET
    gap: float | Unset = UNSET
    reason: AiUncoveredSpendReason | Unset = UNSET
    po_ids: list[str] | Unset = UNSET
    draft_po_ids: list[str] | Unset = UNSET
    pending_po_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoicer_id = self.invoicer_id

        invoicer: str | Unset = UNSET
        if not isinstance(self.invoicer, Unset):
            invoicer = self.invoicer

        label = self.label

        currency = self.currency

        month_to_date = self.month_to_date

        forecast = self.forecast

        covered = self.covered

        gap = self.gap

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason

        po_ids: list[str] | Unset = UNSET
        if not isinstance(self.po_ids, Unset):
            po_ids = self.po_ids

        draft_po_ids: list[str] | Unset = UNSET
        if not isinstance(self.draft_po_ids, Unset):
            draft_po_ids = self.draft_po_ids

        pending_po_ids: list[str] | Unset = UNSET
        if not isinstance(self.pending_po_ids, Unset):
            pending_po_ids = self.pending_po_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoicer_id is not UNSET:
            field_dict["invoicerId"] = invoicer_id
        if invoicer is not UNSET:
            field_dict["invoicer"] = invoicer
        if label is not UNSET:
            field_dict["label"] = label
        if currency is not UNSET:
            field_dict["currency"] = currency
        if month_to_date is not UNSET:
            field_dict["monthToDate"] = month_to_date
        if forecast is not UNSET:
            field_dict["forecast"] = forecast
        if covered is not UNSET:
            field_dict["covered"] = covered
        if gap is not UNSET:
            field_dict["gap"] = gap
        if reason is not UNSET:
            field_dict["reason"] = reason
        if po_ids is not UNSET:
            field_dict["poIds"] = po_ids
        if draft_po_ids is not UNSET:
            field_dict["draftPoIds"] = draft_po_ids
        if pending_po_ids is not UNSET:
            field_dict["pendingPoIds"] = pending_po_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        invoicer_id = d.pop("invoicerId", UNSET)

        _invoicer = d.pop("invoicer", UNSET)
        invoicer: AiUncoveredSpendInvoicer | Unset
        if isinstance(_invoicer, Unset):
            invoicer = UNSET
        else:
            invoicer = check_ai_uncovered_spend_invoicer(_invoicer)

        label = d.pop("label", UNSET)

        currency = d.pop("currency", UNSET)

        month_to_date = d.pop("monthToDate", UNSET)

        forecast = d.pop("forecast", UNSET)

        covered = d.pop("covered", UNSET)

        gap = d.pop("gap", UNSET)

        _reason = d.pop("reason", UNSET)
        reason: AiUncoveredSpendReason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = check_ai_uncovered_spend_reason(_reason)

        po_ids = cast(list[str], d.pop("poIds", UNSET))

        draft_po_ids = cast(list[str], d.pop("draftPoIds", UNSET))

        pending_po_ids = cast(list[str], d.pop("pendingPoIds", UNSET))

        ai_uncovered_spend = cls(
            invoicer_id=invoicer_id,
            invoicer=invoicer,
            label=label,
            currency=currency,
            month_to_date=month_to_date,
            forecast=forecast,
            covered=covered,
            gap=gap,
            reason=reason,
            po_ids=po_ids,
            draft_po_ids=draft_po_ids,
            pending_po_ids=pending_po_ids,
        )

        ai_uncovered_spend.additional_properties = d
        return ai_uncovered_spend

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
