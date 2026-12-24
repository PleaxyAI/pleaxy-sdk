from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_spend_group import AiSpendGroup
    from ..models.ai_spend_response_not_readable_item import (
        AiSpendResponseNotReadableItem,
    )
    from ..models.ai_spend_total import AiSpendTotal
    from ..models.ai_spend_unattributed import AiSpendUnattributed


T = TypeVar("T", bound="AiSpendResponse")


@_attrs_define
class AiSpendResponse:
    """
    Attributes:
        period (str | Unset):
        as_of (str | Unset):
        totals (list[AiSpendTotal] | Unset):
        groups (list[AiSpendGroup] | Unset):
        unattributed (list[AiSpendUnattributed] | Unset):
        not_readable (list[AiSpendResponseNotReadableItem] | Unset):
    """

    period: str | Unset = UNSET
    as_of: str | Unset = UNSET
    totals: list[AiSpendTotal] | Unset = UNSET
    groups: list[AiSpendGroup] | Unset = UNSET
    unattributed: list[AiSpendUnattributed] | Unset = UNSET
    not_readable: list[AiSpendResponseNotReadableItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period = self.period

        as_of = self.as_of

        totals: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.totals, Unset):
            totals = []
            for totals_item_data in self.totals:
                totals_item = totals_item_data.to_dict()
                totals.append(totals_item)

        groups: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.groups, Unset):
            groups = []
            for groups_item_data in self.groups:
                groups_item = groups_item_data.to_dict()
                groups.append(groups_item)

        unattributed: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.unattributed, Unset):
            unattributed = []
            for unattributed_item_data in self.unattributed:
                unattributed_item = unattributed_item_data.to_dict()
                unattributed.append(unattributed_item)

        not_readable: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.not_readable, Unset):
            not_readable = []
            for not_readable_item_data in self.not_readable:
                not_readable_item = not_readable_item_data.to_dict()
                not_readable.append(not_readable_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if period is not UNSET:
            field_dict["period"] = period
        if as_of is not UNSET:
            field_dict["asOf"] = as_of
        if totals is not UNSET:
            field_dict["totals"] = totals
        if groups is not UNSET:
            field_dict["groups"] = groups
        if unattributed is not UNSET:
            field_dict["unattributed"] = unattributed
        if not_readable is not UNSET:
            field_dict["notReadable"] = not_readable

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ai_spend_group import AiSpendGroup
        from ..models.ai_spend_response_not_readable_item import (
            AiSpendResponseNotReadableItem,
        )
        from ..models.ai_spend_total import AiSpendTotal
        from ..models.ai_spend_unattributed import AiSpendUnattributed

        d = dict(src_dict)
        period = d.pop("period", UNSET)

        as_of = d.pop("asOf", UNSET)

        _totals = d.pop("totals", UNSET)
        totals: list[AiSpendTotal] | Unset = UNSET
        if _totals is not UNSET:
            totals = []
            for totals_item_data in _totals:
                totals_item = AiSpendTotal.from_dict(totals_item_data)

                totals.append(totals_item)

        _groups = d.pop("groups", UNSET)
        groups: list[AiSpendGroup] | Unset = UNSET
        if _groups is not UNSET:
            groups = []
            for groups_item_data in _groups:
                groups_item = AiSpendGroup.from_dict(groups_item_data)

                groups.append(groups_item)

        _unattributed = d.pop("unattributed", UNSET)
        unattributed: list[AiSpendUnattributed] | Unset = UNSET
        if _unattributed is not UNSET:
            unattributed = []
            for unattributed_item_data in _unattributed:
                unattributed_item = AiSpendUnattributed.from_dict(
                    unattributed_item_data
                )

                unattributed.append(unattributed_item)

        _not_readable = d.pop("notReadable", UNSET)
        not_readable: list[AiSpendResponseNotReadableItem] | Unset = UNSET
        if _not_readable is not UNSET:
            not_readable = []
            for not_readable_item_data in _not_readable:
                not_readable_item = AiSpendResponseNotReadableItem.from_dict(
                    not_readable_item_data
                )

                not_readable.append(not_readable_item)

        ai_spend_response = cls(
            period=period,
            as_of=as_of,
            totals=totals,
            groups=groups,
            unattributed=unattributed,
            not_readable=not_readable,
        )

        ai_spend_response.additional_properties = d
        return ai_spend_response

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
