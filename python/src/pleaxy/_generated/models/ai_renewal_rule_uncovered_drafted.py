from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="AiRenewalRuleUncoveredDrafted")


@_attrs_define
class AiRenewalRuleUncoveredDrafted:
    """
    Attributes:
        period (str | Unset):
        invoicer_ids (list[str] | Unset):
    """

    period: str | Unset = UNSET
    invoicer_ids: list[str] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period = self.period

        invoicer_ids: list[str] | Unset = UNSET
        if not isinstance(self.invoicer_ids, Unset):
            invoicer_ids = self.invoicer_ids

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if period is not UNSET:
            field_dict["period"] = period
        if invoicer_ids is not UNSET:
            field_dict["invoicerIds"] = invoicer_ids

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        period = d.pop("period", UNSET)

        invoicer_ids = cast(list[str], d.pop("invoicerIds", UNSET))

        ai_renewal_rule_uncovered_drafted = cls(
            period=period,
            invoicer_ids=invoicer_ids,
        )

        ai_renewal_rule_uncovered_drafted.additional_properties = d
        return ai_renewal_rule_uncovered_drafted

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
