from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_cost_center_row import AiCostCenterRow
    from ..models.ai_cost_centers_response_unattributed_item import (
        AiCostCentersResponseUnattributedItem,
    )


T = TypeVar("T", bound="AiCostCentersResponse")


@_attrs_define
class AiCostCentersResponse:
    """
    Attributes:
        period (str | Unset):
        budget_mode (str | Unset):
        rows (list[AiCostCenterRow] | Unset):
        unattributed (list[AiCostCentersResponseUnattributedItem] | Unset):
        thresholds (list[float] | Unset):
    """

    period: str | Unset = UNSET
    budget_mode: str | Unset = UNSET
    rows: list[AiCostCenterRow] | Unset = UNSET
    unattributed: list[AiCostCentersResponseUnattributedItem] | Unset = UNSET
    thresholds: list[float] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period = self.period

        budget_mode = self.budget_mode

        rows: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.rows, Unset):
            rows = []
            for rows_item_data in self.rows:
                rows_item = rows_item_data.to_dict()
                rows.append(rows_item)

        unattributed: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.unattributed, Unset):
            unattributed = []
            for unattributed_item_data in self.unattributed:
                unattributed_item = unattributed_item_data.to_dict()
                unattributed.append(unattributed_item)

        thresholds: list[float] | Unset = UNSET
        if not isinstance(self.thresholds, Unset):
            thresholds = self.thresholds

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if period is not UNSET:
            field_dict["period"] = period
        if budget_mode is not UNSET:
            field_dict["budgetMode"] = budget_mode
        if rows is not UNSET:
            field_dict["rows"] = rows
        if unattributed is not UNSET:
            field_dict["unattributed"] = unattributed
        if thresholds is not UNSET:
            field_dict["thresholds"] = thresholds

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ai_cost_center_row import AiCostCenterRow
        from ..models.ai_cost_centers_response_unattributed_item import (
            AiCostCentersResponseUnattributedItem,
        )

        d = dict(src_dict)
        period = d.pop("period", UNSET)

        budget_mode = d.pop("budgetMode", UNSET)

        _rows = d.pop("rows", UNSET)
        rows: list[AiCostCenterRow] | Unset = UNSET
        if _rows is not UNSET:
            rows = []
            for rows_item_data in _rows:
                rows_item = AiCostCenterRow.from_dict(rows_item_data)

                rows.append(rows_item)

        _unattributed = d.pop("unattributed", UNSET)
        unattributed: list[AiCostCentersResponseUnattributedItem] | Unset = UNSET
        if _unattributed is not UNSET:
            unattributed = []
            for unattributed_item_data in _unattributed:
                unattributed_item = AiCostCentersResponseUnattributedItem.from_dict(
                    unattributed_item_data
                )

                unattributed.append(unattributed_item)

        thresholds = cast(list[float], d.pop("thresholds", UNSET))

        ai_cost_centers_response = cls(
            period=period,
            budget_mode=budget_mode,
            rows=rows,
            unattributed=unattributed,
            thresholds=thresholds,
        )

        ai_cost_centers_response.additional_properties = d
        return ai_cost_centers_response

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
