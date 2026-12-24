from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.get_focus_source_period_result_version import (
    GetFocusSourcePeriodResultVersion,
    check_get_focus_source_period_result_version,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.focus_cost_center_total import FocusCostCenterTotal
    from ..models.focus_invoice_total import FocusInvoiceTotal
    from ..models.get_focus_source_period_result_issuers import (
        GetFocusSourcePeriodResultIssuers,
    )
    from ..models.get_focus_source_period_result_totals import (
        GetFocusSourcePeriodResultTotals,
    )


T = TypeVar("T", bound="GetFocusSourcePeriodResult")


@_attrs_define
class GetFocusSourcePeriodResult:
    """
    Attributes:
        invoices (list[FocusInvoiceTotal] | Unset):
        cost_centers (list[FocusCostCenterTotal] | Unset):
        source_id (str | Unset):
        period (str | Unset):
        rows (float | Unset):
        totals (GetFocusSourcePeriodResultTotals | Unset):
        issuers (GetFocusSourcePeriodResultIssuers | Unset):
        version (GetFocusSourcePeriodResultVersion | Unset):
        as_of (str | Unset):
        rated_chunks (float | Unset):
        provider (str | Unset):
    """

    invoices: list[FocusInvoiceTotal] | Unset = UNSET
    cost_centers: list[FocusCostCenterTotal] | Unset = UNSET
    source_id: str | Unset = UNSET
    period: str | Unset = UNSET
    rows: float | Unset = UNSET
    totals: GetFocusSourcePeriodResultTotals | Unset = UNSET
    issuers: GetFocusSourcePeriodResultIssuers | Unset = UNSET
    version: GetFocusSourcePeriodResultVersion | Unset = UNSET
    as_of: str | Unset = UNSET
    rated_chunks: float | Unset = UNSET
    provider: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.invoices, Unset):
            invoices = []
            for invoices_item_data in self.invoices:
                invoices_item = invoices_item_data.to_dict()
                invoices.append(invoices_item)

        cost_centers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.cost_centers, Unset):
            cost_centers = []
            for cost_centers_item_data in self.cost_centers:
                cost_centers_item = cost_centers_item_data.to_dict()
                cost_centers.append(cost_centers_item)

        source_id = self.source_id

        period = self.period

        rows = self.rows

        totals: dict[str, Any] | Unset = UNSET
        if not isinstance(self.totals, Unset):
            totals = self.totals.to_dict()

        issuers: dict[str, Any] | Unset = UNSET
        if not isinstance(self.issuers, Unset):
            issuers = self.issuers.to_dict()

        version: str | Unset = UNSET
        if not isinstance(self.version, Unset):
            version = self.version

        as_of = self.as_of

        rated_chunks = self.rated_chunks

        provider = self.provider

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoices is not UNSET:
            field_dict["invoices"] = invoices
        if cost_centers is not UNSET:
            field_dict["costCenters"] = cost_centers
        if source_id is not UNSET:
            field_dict["sourceId"] = source_id
        if period is not UNSET:
            field_dict["period"] = period
        if rows is not UNSET:
            field_dict["rows"] = rows
        if totals is not UNSET:
            field_dict["totals"] = totals
        if issuers is not UNSET:
            field_dict["issuers"] = issuers
        if version is not UNSET:
            field_dict["version"] = version
        if as_of is not UNSET:
            field_dict["asOf"] = as_of
        if rated_chunks is not UNSET:
            field_dict["ratedChunks"] = rated_chunks
        if provider is not UNSET:
            field_dict["provider"] = provider

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.focus_cost_center_total import FocusCostCenterTotal
        from ..models.focus_invoice_total import FocusInvoiceTotal
        from ..models.get_focus_source_period_result_issuers import (
            GetFocusSourcePeriodResultIssuers,
        )
        from ..models.get_focus_source_period_result_totals import (
            GetFocusSourcePeriodResultTotals,
        )

        d = dict(src_dict)
        _invoices = d.pop("invoices", UNSET)
        invoices: list[FocusInvoiceTotal] | Unset = UNSET
        if _invoices is not UNSET:
            invoices = []
            for invoices_item_data in _invoices:
                invoices_item = FocusInvoiceTotal.from_dict(invoices_item_data)

                invoices.append(invoices_item)

        _cost_centers = d.pop("costCenters", UNSET)
        cost_centers: list[FocusCostCenterTotal] | Unset = UNSET
        if _cost_centers is not UNSET:
            cost_centers = []
            for cost_centers_item_data in _cost_centers:
                cost_centers_item = FocusCostCenterTotal.from_dict(
                    cost_centers_item_data
                )

                cost_centers.append(cost_centers_item)

        source_id = d.pop("sourceId", UNSET)

        period = d.pop("period", UNSET)

        rows = d.pop("rows", UNSET)

        _totals = d.pop("totals", UNSET)
        totals: GetFocusSourcePeriodResultTotals | Unset
        if isinstance(_totals, Unset):
            totals = UNSET
        else:
            totals = GetFocusSourcePeriodResultTotals.from_dict(_totals)

        _issuers = d.pop("issuers", UNSET)
        issuers: GetFocusSourcePeriodResultIssuers | Unset
        if isinstance(_issuers, Unset):
            issuers = UNSET
        else:
            issuers = GetFocusSourcePeriodResultIssuers.from_dict(_issuers)

        _version = d.pop("version", UNSET)
        version: GetFocusSourcePeriodResultVersion | Unset
        if isinstance(_version, Unset):
            version = UNSET
        else:
            version = check_get_focus_source_period_result_version(_version)

        as_of = d.pop("asOf", UNSET)

        rated_chunks = d.pop("ratedChunks", UNSET)

        provider = d.pop("provider", UNSET)

        get_focus_source_period_result = cls(
            invoices=invoices,
            cost_centers=cost_centers,
            source_id=source_id,
            period=period,
            rows=rows,
            totals=totals,
            issuers=issuers,
            version=version,
            as_of=as_of,
            rated_chunks=rated_chunks,
            provider=provider,
        )

        get_focus_source_period_result.additional_properties = d
        return get_focus_source_period_result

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
