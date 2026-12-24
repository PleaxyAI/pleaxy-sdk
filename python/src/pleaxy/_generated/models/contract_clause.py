from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.contract_clause_index import (
    ContractClauseIndex,
    check_contract_clause_index,
)
from ..models.contract_clause_kind import ContractClauseKind, check_contract_clause_kind
from ..models.contract_clause_per import ContractClausePer, check_contract_clause_per
from ..models.contract_clause_tier_basis import (
    ContractClauseTierBasis,
    check_contract_clause_tier_basis,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contract_clause_edited import ContractClauseEdited
    from ..models.contract_clause_pay_by_type_0 import ContractClausePayByType0
    from ..models.contract_clause_pay_by_type_1 import ContractClausePayByType1
    from ..models.contract_clause_pay_by_type_2 import ContractClausePayByType2
    from ..models.contract_milestone import ContractMilestone
    from ..models.price_tier import PriceTier
    from ..models.termination_window import TerminationWindow


T = TypeVar("T", bound="ContractClause")


@_attrs_define
class ContractClause:
    """
    Attributes:
        kind (ContractClauseKind | Unset):
        summary (str | Unset):
        percent (float | Unset):
        excludes (list[str] | Unset):
        applies_to (list[str] | Unset):
        amount (float | Unset):
        per (ContractClausePer | Unset):
        pay_by (ContractClausePayByType0 | ContractClausePayByType1 | ContractClausePayByType2 | Unset):
        cap_percent (float | Unset):
        notice_days (float | Unset):
        auto_renews (bool | Unset):
        index (ContractClauseIndex | Unset):
        plus_percent (float | Unset):
        floor_percent (float | Unset):
        review_month (float | Unset):
        milestones (list[ContractMilestone] | Unset):
        milestones_need_confirmation (bool | Unset):
        convenience_windows (list[TerminationWindow] | Unset):
        page (float | Unset):
        quote (str | Unset):
        import_id (str | Unset):
        version (float | Unset):
        removed_in_version (float | Unset):
        edited (ContractClauseEdited | Unset):
        tiers (list[PriceTier] | Unset):
        tier_basis (ContractClauseTierBasis | Unset):
        tier_unit (str | Unset):
        graduated (bool | Unset):
    """

    kind: ContractClauseKind | Unset = UNSET
    summary: str | Unset = UNSET
    percent: float | Unset = UNSET
    excludes: list[str] | Unset = UNSET
    applies_to: list[str] | Unset = UNSET
    amount: float | Unset = UNSET
    per: ContractClausePer | Unset = UNSET
    pay_by: (
        ContractClausePayByType0
        | ContractClausePayByType1
        | ContractClausePayByType2
        | Unset
    ) = UNSET
    cap_percent: float | Unset = UNSET
    notice_days: float | Unset = UNSET
    auto_renews: bool | Unset = UNSET
    index: ContractClauseIndex | Unset = UNSET
    plus_percent: float | Unset = UNSET
    floor_percent: float | Unset = UNSET
    review_month: float | Unset = UNSET
    milestones: list[ContractMilestone] | Unset = UNSET
    milestones_need_confirmation: bool | Unset = UNSET
    convenience_windows: list[TerminationWindow] | Unset = UNSET
    page: float | Unset = UNSET
    quote: str | Unset = UNSET
    import_id: str | Unset = UNSET
    version: float | Unset = UNSET
    removed_in_version: float | Unset = UNSET
    edited: ContractClauseEdited | Unset = UNSET
    tiers: list[PriceTier] | Unset = UNSET
    tier_basis: ContractClauseTierBasis | Unset = UNSET
    tier_unit: str | Unset = UNSET
    graduated: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.contract_clause_pay_by_type_0 import ContractClausePayByType0
        from ..models.contract_clause_pay_by_type_1 import ContractClausePayByType1

        kind: str | Unset = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        summary = self.summary

        percent = self.percent

        excludes: list[str] | Unset = UNSET
        if not isinstance(self.excludes, Unset):
            excludes = self.excludes

        applies_to: list[str] | Unset = UNSET
        if not isinstance(self.applies_to, Unset):
            applies_to = self.applies_to

        amount = self.amount

        per: str | Unset = UNSET
        if not isinstance(self.per, Unset):
            per = self.per

        pay_by: dict[str, Any] | Unset
        if isinstance(self.pay_by, Unset):
            pay_by = UNSET
        elif isinstance(self.pay_by, ContractClausePayByType0) or isinstance(
            self.pay_by, ContractClausePayByType1
        ):
            pay_by = self.pay_by.to_dict()
        else:
            pay_by = self.pay_by.to_dict()

        cap_percent = self.cap_percent

        notice_days = self.notice_days

        auto_renews = self.auto_renews

        index: str | Unset = UNSET
        if not isinstance(self.index, Unset):
            index = self.index

        plus_percent = self.plus_percent

        floor_percent = self.floor_percent

        review_month = self.review_month

        milestones: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.milestones, Unset):
            milestones = []
            for milestones_item_data in self.milestones:
                milestones_item = milestones_item_data.to_dict()
                milestones.append(milestones_item)

        milestones_need_confirmation = self.milestones_need_confirmation

        convenience_windows: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.convenience_windows, Unset):
            convenience_windows = []
            for convenience_windows_item_data in self.convenience_windows:
                convenience_windows_item = convenience_windows_item_data.to_dict()
                convenience_windows.append(convenience_windows_item)

        page = self.page

        quote = self.quote

        import_id = self.import_id

        version = self.version

        removed_in_version = self.removed_in_version

        edited: dict[str, Any] | Unset = UNSET
        if not isinstance(self.edited, Unset):
            edited = self.edited.to_dict()

        tiers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tiers, Unset):
            tiers = []
            for tiers_item_data in self.tiers:
                tiers_item = tiers_item_data.to_dict()
                tiers.append(tiers_item)

        tier_basis: str | Unset = UNSET
        if not isinstance(self.tier_basis, Unset):
            tier_basis = self.tier_basis

        tier_unit = self.tier_unit

        graduated = self.graduated

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if kind is not UNSET:
            field_dict["kind"] = kind
        if summary is not UNSET:
            field_dict["summary"] = summary
        if percent is not UNSET:
            field_dict["percent"] = percent
        if excludes is not UNSET:
            field_dict["excludes"] = excludes
        if applies_to is not UNSET:
            field_dict["appliesTo"] = applies_to
        if amount is not UNSET:
            field_dict["amount"] = amount
        if per is not UNSET:
            field_dict["per"] = per
        if pay_by is not UNSET:
            field_dict["payBy"] = pay_by
        if cap_percent is not UNSET:
            field_dict["capPercent"] = cap_percent
        if notice_days is not UNSET:
            field_dict["noticeDays"] = notice_days
        if auto_renews is not UNSET:
            field_dict["autoRenews"] = auto_renews
        if index is not UNSET:
            field_dict["index"] = index
        if plus_percent is not UNSET:
            field_dict["plusPercent"] = plus_percent
        if floor_percent is not UNSET:
            field_dict["floorPercent"] = floor_percent
        if review_month is not UNSET:
            field_dict["reviewMonth"] = review_month
        if milestones is not UNSET:
            field_dict["milestones"] = milestones
        if milestones_need_confirmation is not UNSET:
            field_dict["milestonesNeedConfirmation"] = milestones_need_confirmation
        if convenience_windows is not UNSET:
            field_dict["convenienceWindows"] = convenience_windows
        if page is not UNSET:
            field_dict["page"] = page
        if quote is not UNSET:
            field_dict["quote"] = quote
        if import_id is not UNSET:
            field_dict["importId"] = import_id
        if version is not UNSET:
            field_dict["version"] = version
        if removed_in_version is not UNSET:
            field_dict["removedInVersion"] = removed_in_version
        if edited is not UNSET:
            field_dict["edited"] = edited
        if tiers is not UNSET:
            field_dict["tiers"] = tiers
        if tier_basis is not UNSET:
            field_dict["tierBasis"] = tier_basis
        if tier_unit is not UNSET:
            field_dict["tierUnit"] = tier_unit
        if graduated is not UNSET:
            field_dict["graduated"] = graduated

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.contract_clause_edited import ContractClauseEdited
        from ..models.contract_clause_pay_by_type_0 import ContractClausePayByType0
        from ..models.contract_clause_pay_by_type_1 import ContractClausePayByType1
        from ..models.contract_clause_pay_by_type_2 import ContractClausePayByType2
        from ..models.contract_milestone import ContractMilestone
        from ..models.price_tier import PriceTier
        from ..models.termination_window import TerminationWindow

        d = dict(src_dict)
        _kind = d.pop("kind", UNSET)
        kind: ContractClauseKind | Unset
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_contract_clause_kind(_kind)

        summary = d.pop("summary", UNSET)

        percent = d.pop("percent", UNSET)

        excludes = cast(list[str], d.pop("excludes", UNSET))

        applies_to = cast(list[str], d.pop("appliesTo", UNSET))

        amount = d.pop("amount", UNSET)

        _per = d.pop("per", UNSET)
        per: ContractClausePer | Unset
        if isinstance(_per, Unset):
            per = UNSET
        else:
            per = check_contract_clause_per(_per)

        def _parse_pay_by(
            data: object,
        ) -> (
            ContractClausePayByType0
            | ContractClausePayByType1
            | ContractClausePayByType2
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pay_by_type_0 = ContractClausePayByType0.from_dict(data)

                return pay_by_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pay_by_type_1 = ContractClausePayByType1.from_dict(data)

                return pay_by_type_1
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            pay_by_type_2 = ContractClausePayByType2.from_dict(data)

            return pay_by_type_2

        pay_by = _parse_pay_by(d.pop("payBy", UNSET))

        cap_percent = d.pop("capPercent", UNSET)

        notice_days = d.pop("noticeDays", UNSET)

        auto_renews = d.pop("autoRenews", UNSET)

        _index = d.pop("index", UNSET)
        index: ContractClauseIndex | Unset
        if isinstance(_index, Unset):
            index = UNSET
        else:
            index = check_contract_clause_index(_index)

        plus_percent = d.pop("plusPercent", UNSET)

        floor_percent = d.pop("floorPercent", UNSET)

        review_month = d.pop("reviewMonth", UNSET)

        _milestones = d.pop("milestones", UNSET)
        milestones: list[ContractMilestone] | Unset = UNSET
        if _milestones is not UNSET:
            milestones = []
            for milestones_item_data in _milestones:
                milestones_item = ContractMilestone.from_dict(milestones_item_data)

                milestones.append(milestones_item)

        milestones_need_confirmation = d.pop("milestonesNeedConfirmation", UNSET)

        _convenience_windows = d.pop("convenienceWindows", UNSET)
        convenience_windows: list[TerminationWindow] | Unset = UNSET
        if _convenience_windows is not UNSET:
            convenience_windows = []
            for convenience_windows_item_data in _convenience_windows:
                convenience_windows_item = TerminationWindow.from_dict(
                    convenience_windows_item_data
                )

                convenience_windows.append(convenience_windows_item)

        page = d.pop("page", UNSET)

        quote = d.pop("quote", UNSET)

        import_id = d.pop("importId", UNSET)

        version = d.pop("version", UNSET)

        removed_in_version = d.pop("removedInVersion", UNSET)

        _edited = d.pop("edited", UNSET)
        edited: ContractClauseEdited | Unset
        if isinstance(_edited, Unset):
            edited = UNSET
        else:
            edited = ContractClauseEdited.from_dict(_edited)

        _tiers = d.pop("tiers", UNSET)
        tiers: list[PriceTier] | Unset = UNSET
        if _tiers is not UNSET:
            tiers = []
            for tiers_item_data in _tiers:
                tiers_item = PriceTier.from_dict(tiers_item_data)

                tiers.append(tiers_item)

        _tier_basis = d.pop("tierBasis", UNSET)
        tier_basis: ContractClauseTierBasis | Unset
        if isinstance(_tier_basis, Unset):
            tier_basis = UNSET
        else:
            tier_basis = check_contract_clause_tier_basis(_tier_basis)

        tier_unit = d.pop("tierUnit", UNSET)

        graduated = d.pop("graduated", UNSET)

        contract_clause = cls(
            kind=kind,
            summary=summary,
            percent=percent,
            excludes=excludes,
            applies_to=applies_to,
            amount=amount,
            per=per,
            pay_by=pay_by,
            cap_percent=cap_percent,
            notice_days=notice_days,
            auto_renews=auto_renews,
            index=index,
            plus_percent=plus_percent,
            floor_percent=floor_percent,
            review_month=review_month,
            milestones=milestones,
            milestones_need_confirmation=milestones_need_confirmation,
            convenience_windows=convenience_windows,
            page=page,
            quote=quote,
            import_id=import_id,
            version=version,
            removed_in_version=removed_in_version,
            edited=edited,
            tiers=tiers,
            tier_basis=tier_basis,
            tier_unit=tier_unit,
            graduated=graduated,
        )

        contract_clause.additional_properties = d
        return contract_clause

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
