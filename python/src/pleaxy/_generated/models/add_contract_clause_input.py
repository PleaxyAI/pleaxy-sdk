from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.add_contract_clause_input_index import (
    AddContractClauseInputIndex,
    check_add_contract_clause_input_index,
)
from ..models.add_contract_clause_input_kind import (
    AddContractClauseInputKind,
    check_add_contract_clause_input_kind,
)
from ..models.add_contract_clause_input_per import (
    AddContractClauseInputPer,
    check_add_contract_clause_input_per,
)
from ..models.add_contract_clause_input_tier_basis import (
    AddContractClauseInputTierBasis,
    check_add_contract_clause_input_tier_basis,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contract_milestone_input import ContractMilestoneInput
    from ..models.due_rule_input import DueRuleInput
    from ..models.price_tier_input import PriceTierInput
    from ..models.termination_window_input import TerminationWindowInput


T = TypeVar("T", bound="AddContractClauseInput")


@_attrs_define
class AddContractClauseInput:
    """
    Attributes:
        summary (str): What the clause says, in a line: shown with it, and to whoever confirms a billing audit.
        kind (AddContractClauseInputKind):
        percent (Union[Unset, float]): A discount: the percentage off what is billed (9 for 9%).
        excludes (Union[Unset, List[str]]): A percentage discount: what it doesn't apply to, in the words an invoice
            line uses.
        applies_to (Union[Unset, List[str]]): A percentage discount or tiers covering only part of what is billed: what
            they cover.
        amount (Union[Unset, float]): A minimum commitment's amount, or a fixed discount or credit's, in the contract's
            currency.
        per (Union[Unset, AddContractClauseInputPer]): The period the amount or tiers count over; `invoice` for a fixed
            discount only.
        tiers (Union[Unset, List['PriceTierInput']]): Tiered pricing: each tier, in order.
        tier_basis (Union[Unset, AddContractClauseInputTierBasis]):
        tier_unit (Union[Unset, str]): Quantity tiers: the unit volume and prices are in (GB, TB, hour).
        graduated (Union[Unset, bool]): Each tier's price applies only within it (true), or reaching a tier prices
            everything at it (false).
        pay_by (Union[Unset, DueRuleInput]):
        cap_percent (Union[Unset, float]): A price increase clause: the most rates may rise in a year, in percent (5 for
            5%; 0 for none). With `index`, the cap on the rise the index allows.
        index (Union[Unset, AddContractClauseInputIndex]): A price increase clause tied to an index: the index rates
            follow (US CPI-U, euro area HICP, UK CPI).
        plus_percent (Union[Unset, float]): An index-linked increase: the margin over the index's change, in percent (2
            for "CPI + 2%").
        floor_percent (Union[Unset, float]): An index-linked increase: the least the rates may rise in a year, in
            percent, whatever the index does.
        review_month (Union[Unset, float]): An index-linked increase: the month prices are reviewed in, 1 to 12. The
            index's year to the month before it is measured.
        milestones (Union[Unset, List['ContractMilestoneInput']]): Payment terms by milestone: each milestone, in order.
        milestones_need_confirmation (Union[Unset, bool]): Payment terms by milestone: an invoice may bill a milestone
            only once the buyer confirmed it.
        convenience_windows (Union[Unset, List['TerminationWindowInput']]): A termination clause: the windows a
            termination for convenience may take effect in.
        notice_days (Union[Unset, float]): A renewal or termination clause: how many days notice must be given (0 to
            730) - before the end date, or a termination window's last day.
        auto_renews (Union[Unset, bool]): A renewal clause: the contract renews by itself unless notice is given.
    """

    summary: str
    kind: AddContractClauseInputKind
    percent: Union[Unset, float] = UNSET
    excludes: Union[Unset, List[str]] = UNSET
    applies_to: Union[Unset, List[str]] = UNSET
    amount: Union[Unset, float] = UNSET
    per: Union[Unset, AddContractClauseInputPer] = UNSET
    tiers: Union[Unset, List["PriceTierInput"]] = UNSET
    tier_basis: Union[Unset, AddContractClauseInputTierBasis] = UNSET
    tier_unit: Union[Unset, str] = UNSET
    graduated: Union[Unset, bool] = UNSET
    pay_by: Union[Unset, "DueRuleInput"] = UNSET
    cap_percent: Union[Unset, float] = UNSET
    index: Union[Unset, AddContractClauseInputIndex] = UNSET
    plus_percent: Union[Unset, float] = UNSET
    floor_percent: Union[Unset, float] = UNSET
    review_month: Union[Unset, float] = UNSET
    milestones: Union[Unset, List["ContractMilestoneInput"]] = UNSET
    milestones_need_confirmation: Union[Unset, bool] = UNSET
    convenience_windows: Union[Unset, List["TerminationWindowInput"]] = UNSET
    notice_days: Union[Unset, float] = UNSET
    auto_renews: Union[Unset, bool] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        summary = self.summary

        kind: str = self.kind

        percent = self.percent

        excludes: Union[Unset, List[str]] = UNSET
        if not isinstance(self.excludes, Unset):
            excludes = self.excludes

        applies_to: Union[Unset, List[str]] = UNSET
        if not isinstance(self.applies_to, Unset):
            applies_to = self.applies_to

        amount = self.amount

        per: Union[Unset, str] = UNSET
        if not isinstance(self.per, Unset):
            per = self.per

        tiers: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.tiers, Unset):
            tiers = []
            for tiers_item_data in self.tiers:
                tiers_item = tiers_item_data.to_dict()
                tiers.append(tiers_item)

        tier_basis: Union[Unset, str] = UNSET
        if not isinstance(self.tier_basis, Unset):
            tier_basis = self.tier_basis

        tier_unit = self.tier_unit

        graduated = self.graduated

        pay_by: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.pay_by, Unset):
            pay_by = self.pay_by.to_dict()

        cap_percent = self.cap_percent

        index: Union[Unset, str] = UNSET
        if not isinstance(self.index, Unset):
            index = self.index

        plus_percent = self.plus_percent

        floor_percent = self.floor_percent

        review_month = self.review_month

        milestones: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.milestones, Unset):
            milestones = []
            for milestones_item_data in self.milestones:
                milestones_item = milestones_item_data.to_dict()
                milestones.append(milestones_item)

        milestones_need_confirmation = self.milestones_need_confirmation

        convenience_windows: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.convenience_windows, Unset):
            convenience_windows = []
            for convenience_windows_item_data in self.convenience_windows:
                convenience_windows_item = convenience_windows_item_data.to_dict()
                convenience_windows.append(convenience_windows_item)

        notice_days = self.notice_days

        auto_renews = self.auto_renews

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "summary": summary,
                "kind": kind,
            }
        )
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
        if tiers is not UNSET:
            field_dict["tiers"] = tiers
        if tier_basis is not UNSET:
            field_dict["tierBasis"] = tier_basis
        if tier_unit is not UNSET:
            field_dict["tierUnit"] = tier_unit
        if graduated is not UNSET:
            field_dict["graduated"] = graduated
        if pay_by is not UNSET:
            field_dict["payBy"] = pay_by
        if cap_percent is not UNSET:
            field_dict["capPercent"] = cap_percent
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
        if notice_days is not UNSET:
            field_dict["noticeDays"] = notice_days
        if auto_renews is not UNSET:
            field_dict["autoRenews"] = auto_renews

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.contract_milestone_input import ContractMilestoneInput
        from ..models.due_rule_input import DueRuleInput
        from ..models.price_tier_input import PriceTierInput
        from ..models.termination_window_input import TerminationWindowInput

        d = src_dict.copy()
        summary = d.pop("summary")

        kind = check_add_contract_clause_input_kind(d.pop("kind"))

        percent = d.pop("percent", UNSET)

        excludes = cast(List[str], d.pop("excludes", UNSET))

        applies_to = cast(List[str], d.pop("appliesTo", UNSET))

        amount = d.pop("amount", UNSET)

        _per = d.pop("per", UNSET)
        per: Union[Unset, AddContractClauseInputPer]
        if isinstance(_per, Unset):
            per = UNSET
        else:
            per = check_add_contract_clause_input_per(_per)

        tiers = []
        _tiers = d.pop("tiers", UNSET)
        for tiers_item_data in _tiers or []:
            tiers_item = PriceTierInput.from_dict(tiers_item_data)

            tiers.append(tiers_item)

        _tier_basis = d.pop("tierBasis", UNSET)
        tier_basis: Union[Unset, AddContractClauseInputTierBasis]
        if isinstance(_tier_basis, Unset):
            tier_basis = UNSET
        else:
            tier_basis = check_add_contract_clause_input_tier_basis(_tier_basis)

        tier_unit = d.pop("tierUnit", UNSET)

        graduated = d.pop("graduated", UNSET)

        _pay_by = d.pop("payBy", UNSET)
        pay_by: Union[Unset, DueRuleInput]
        if isinstance(_pay_by, Unset):
            pay_by = UNSET
        else:
            pay_by = DueRuleInput.from_dict(_pay_by)

        cap_percent = d.pop("capPercent", UNSET)

        _index = d.pop("index", UNSET)
        index: Union[Unset, AddContractClauseInputIndex]
        if isinstance(_index, Unset):
            index = UNSET
        else:
            index = check_add_contract_clause_input_index(_index)

        plus_percent = d.pop("plusPercent", UNSET)

        floor_percent = d.pop("floorPercent", UNSET)

        review_month = d.pop("reviewMonth", UNSET)

        milestones = []
        _milestones = d.pop("milestones", UNSET)
        for milestones_item_data in _milestones or []:
            milestones_item = ContractMilestoneInput.from_dict(milestones_item_data)

            milestones.append(milestones_item)

        milestones_need_confirmation = d.pop("milestonesNeedConfirmation", UNSET)

        convenience_windows = []
        _convenience_windows = d.pop("convenienceWindows", UNSET)
        for convenience_windows_item_data in _convenience_windows or []:
            convenience_windows_item = TerminationWindowInput.from_dict(
                convenience_windows_item_data
            )

            convenience_windows.append(convenience_windows_item)

        notice_days = d.pop("noticeDays", UNSET)

        auto_renews = d.pop("autoRenews", UNSET)

        add_contract_clause_input = cls(
            summary=summary,
            kind=kind,
            percent=percent,
            excludes=excludes,
            applies_to=applies_to,
            amount=amount,
            per=per,
            tiers=tiers,
            tier_basis=tier_basis,
            tier_unit=tier_unit,
            graduated=graduated,
            pay_by=pay_by,
            cap_percent=cap_percent,
            index=index,
            plus_percent=plus_percent,
            floor_percent=floor_percent,
            review_month=review_month,
            milestones=milestones,
            milestones_need_confirmation=milestones_need_confirmation,
            convenience_windows=convenience_windows,
            notice_days=notice_days,
            auto_renews=auto_renews,
        )

        add_contract_clause_input.additional_properties = d
        return add_contract_clause_input

    @property
    def additional_keys(self) -> List[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
