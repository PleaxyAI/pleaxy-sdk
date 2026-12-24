from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.ai_saving_recommendation import AiSavingRecommendation
    from ..models.ai_uncovered_spend import AiUncoveredSpend


T = TypeVar("T", bound="AiRecommendations")


@_attrs_define
class AiRecommendations:
    """
    Attributes:
        period (str | Unset):
        basis_period (str | Unset):
        uncovered (list[AiUncoveredSpend] | Unset):
        accounts (list[AiUncoveredSpend] | Unset):
        savings (list[AiSavingRecommendation] | Unset):
    """

    period: str | Unset = UNSET
    basis_period: str | Unset = UNSET
    uncovered: list[AiUncoveredSpend] | Unset = UNSET
    accounts: list[AiUncoveredSpend] | Unset = UNSET
    savings: list[AiSavingRecommendation] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        period = self.period

        basis_period = self.basis_period

        uncovered: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.uncovered, Unset):
            uncovered = []
            for uncovered_item_data in self.uncovered:
                uncovered_item = uncovered_item_data.to_dict()
                uncovered.append(uncovered_item)

        accounts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.accounts, Unset):
            accounts = []
            for accounts_item_data in self.accounts:
                accounts_item = accounts_item_data.to_dict()
                accounts.append(accounts_item)

        savings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.savings, Unset):
            savings = []
            for savings_item_data in self.savings:
                savings_item = savings_item_data.to_dict()
                savings.append(savings_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if period is not UNSET:
            field_dict["period"] = period
        if basis_period is not UNSET:
            field_dict["basisPeriod"] = basis_period
        if uncovered is not UNSET:
            field_dict["uncovered"] = uncovered
        if accounts is not UNSET:
            field_dict["accounts"] = accounts
        if savings is not UNSET:
            field_dict["savings"] = savings

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.ai_saving_recommendation import AiSavingRecommendation
        from ..models.ai_uncovered_spend import AiUncoveredSpend

        d = dict(src_dict)
        period = d.pop("period", UNSET)

        basis_period = d.pop("basisPeriod", UNSET)

        _uncovered = d.pop("uncovered", UNSET)
        uncovered: list[AiUncoveredSpend] | Unset = UNSET
        if _uncovered is not UNSET:
            uncovered = []
            for uncovered_item_data in _uncovered:
                uncovered_item = AiUncoveredSpend.from_dict(uncovered_item_data)

                uncovered.append(uncovered_item)

        _accounts = d.pop("accounts", UNSET)
        accounts: list[AiUncoveredSpend] | Unset = UNSET
        if _accounts is not UNSET:
            accounts = []
            for accounts_item_data in _accounts:
                accounts_item = AiUncoveredSpend.from_dict(accounts_item_data)

                accounts.append(accounts_item)

        _savings = d.pop("savings", UNSET)
        savings: list[AiSavingRecommendation] | Unset = UNSET
        if _savings is not UNSET:
            savings = []
            for savings_item_data in _savings:
                savings_item = AiSavingRecommendation.from_dict(savings_item_data)

                savings.append(savings_item)

        ai_recommendations = cls(
            period=period,
            basis_period=basis_period,
            uncovered=uncovered,
            accounts=accounts,
            savings=savings,
        )

        ai_recommendations.additional_properties = d
        return ai_recommendations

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
