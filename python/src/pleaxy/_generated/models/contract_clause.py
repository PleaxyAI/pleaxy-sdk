from typing import (
    TYPE_CHECKING,
    Any,
    Dict,
    List,
    Type,
    TypeVar,
    Union,
    cast,
)

from attrs import define as _attrs_define
from attrs import field as _attrs_field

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
        kind (Union[Unset, ContractClauseKind]):
        summary (Union[Unset, str]):
        percent (Union[Unset, float]):
        excludes (Union[Unset, List[str]]):
        applies_to (Union[Unset, List[str]]):
        amount (Union[Unset, float]):
        per (Union[Unset, ContractClausePer]):
        pay_by (Union['ContractClausePayByType0', 'ContractClausePayByType1', 'ContractClausePayByType2', Unset]):
        cap_percent (Union[Unset, float]):
        notice_days (Union[Unset, float]):
        auto_renews (Union[Unset, bool]):
        index (Union[Unset, ContractClauseIndex]):
        plus_percent (Union[Unset, float]):
        floor_percent (Union[Unset, float]):
        review_month (Union[Unset, float]):
        milestones (Union[Unset, List['ContractMilestone']]):
        milestones_need_confirmation (Union[Unset, bool]):
        convenience_windows (Union[Unset, List['TerminationWindow']]):
        page (Union[Unset, float]):
        quote (Union[Unset, str]):
        import_id (Union[Unset, str]):
        version (Union[Unset, float]):
        removed_in_version (Union[Unset, float]):
        edited (Union[Unset, ContractClauseEdited]):
        tiers (Union[Unset, List['PriceTier']]):
        tier_basis (Union[Unset, ContractClauseTierBasis]):
        tier_unit (Union[Unset, str]):
        graduated (Union[Unset, bool]):
    """

    kind: Union[Unset, ContractClauseKind] = UNSET
    summary: Union[Unset, str] = UNSET
    percent: Union[Unset, float] = UNSET
    excludes: Union[Unset, List[str]] = UNSET
    applies_to: Union[Unset, List[str]] = UNSET
    amount: Union[Unset, float] = UNSET
    per: Union[Unset, ContractClausePer] = UNSET
    pay_by: Union[
        "ContractClausePayByType0",
        "ContractClausePayByType1",
        "ContractClausePayByType2",
        Unset,
    ] = UNSET
    cap_percent: Union[Unset, float] = UNSET
    notice_days: Union[Unset, float] = UNSET
    auto_renews: Union[Unset, bool] = UNSET
    index: Union[Unset, ContractClauseIndex] = UNSET
    plus_percent: Union[Unset, float] = UNSET
    floor_percent: Union[Unset, float] = UNSET
    review_month: Union[Unset, float] = UNSET
    milestones: Union[Unset, List["ContractMilestone"]] = UNSET
    milestones_need_confirmation: Union[Unset, bool] = UNSET
    convenience_windows: Union[Unset, List["TerminationWindow"]] = UNSET
    page: Union[Unset, float] = UNSET
    quote: Union[Unset, str] = UNSET
    import_id: Union[Unset, str] = UNSET
    version: Union[Unset, float] = UNSET
    removed_in_version: Union[Unset, float] = UNSET
    edited: Union[Unset, "ContractClauseEdited"] = UNSET
    tiers: Union[Unset, List["PriceTier"]] = UNSET
    tier_basis: Union[Unset, ContractClauseTierBasis] = UNSET
    tier_unit: Union[Unset, str] = UNSET
    graduated: Union[Unset, bool] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        from ..models.contract_clause_pay_by_type_0 import ContractClausePayByType0
        from ..models.contract_clause_pay_by_type_1 import ContractClausePayByType1

        kind: Union[Unset, str] = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        summary = self.summary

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

        pay_by: Union[Dict[str, Any], Unset]
        if isinstance(self.pay_by, Unset):
            pay_by = UNSET
        elif isinstance(self.pay_by, ContractClausePayByType0):
            pay_by = self.pay_by.to_dict()
        elif isinstance(self.pay_by, ContractClausePayByType1):
            pay_by = self.pay_by.to_dict()
        else:
            pay_by = self.pay_by.to_dict()

        cap_percent = self.cap_percent

        notice_days = self.notice_days

        auto_renews = self.auto_renews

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

        page = self.page

        quote = self.quote

        import_id = self.import_id

        version = self.version

        removed_in_version = self.removed_in_version

        edited: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.edited, Unset):
            edited = self.edited.to_dict()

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

        field_dict: Dict[str, Any] = {}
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
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.contract_clause_edited import ContractClauseEdited
        from ..models.contract_clause_pay_by_type_0 import ContractClausePayByType0
        from ..models.contract_clause_pay_by_type_1 import ContractClausePayByType1
        from ..models.contract_clause_pay_by_type_2 import ContractClausePayByType2
        from ..models.contract_milestone import ContractMilestone
        from ..models.price_tier import PriceTier
        from ..models.termination_window import TerminationWindow

        d = src_dict.copy()
        _kind = d.pop("kind", UNSET)
        kind: Union[Unset, ContractClauseKind]
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_contract_clause_kind(_kind)

        summary = d.pop("summary", UNSET)

        percent = d.pop("percent", UNSET)

        excludes = cast(List[str], d.pop("excludes", UNSET))

        applies_to = cast(List[str], d.pop("appliesTo", UNSET))

        amount = d.pop("amount", UNSET)

        _per = d.pop("per", UNSET)
        per: Union[Unset, ContractClausePer]
        if isinstance(_per, Unset):
            per = UNSET
        else:
            per = check_contract_clause_per(_per)

        def _parse_pay_by(
            data: object,
        ) -> Union[
            "ContractClausePayByType0",
            "ContractClausePayByType1",
            "ContractClausePayByType2",
            Unset,
        ]:
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pay_by_type_0 = ContractClausePayByType0.from_dict(data)

                return pay_by_type_0
            except:  # noqa: E722
                pass
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                pay_by_type_1 = ContractClausePayByType1.from_dict(data)

                return pay_by_type_1
            except:  # noqa: E722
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
        index: Union[Unset, ContractClauseIndex]
        if isinstance(_index, Unset):
            index = UNSET
        else:
            index = check_contract_clause_index(_index)

        plus_percent = d.pop("plusPercent", UNSET)

        floor_percent = d.pop("floorPercent", UNSET)

        review_month = d.pop("reviewMonth", UNSET)

        milestones = []
        _milestones = d.pop("milestones", UNSET)
        for milestones_item_data in _milestones or []:
            milestones_item = ContractMilestone.from_dict(milestones_item_data)

            milestones.append(milestones_item)

        milestones_need_confirmation = d.pop("milestonesNeedConfirmation", UNSET)

        convenience_windows = []
        _convenience_windows = d.pop("convenienceWindows", UNSET)
        for convenience_windows_item_data in _convenience_windows or []:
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
        edited: Union[Unset, ContractClauseEdited]
        if isinstance(_edited, Unset):
            edited = UNSET
        else:
            edited = ContractClauseEdited.from_dict(_edited)

        tiers = []
        _tiers = d.pop("tiers", UNSET)
        for tiers_item_data in _tiers or []:
            tiers_item = PriceTier.from_dict(tiers_item_data)

            tiers.append(tiers_item)

        _tier_basis = d.pop("tierBasis", UNSET)
        tier_basis: Union[Unset, ContractClauseTierBasis]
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
