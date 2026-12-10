from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.renewal_brief_status import RenewalBriefStatus, check_renewal_brief_status
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.renewal_brief_commitments_item import RenewalBriefCommitmentsItem
    from ..models.renewal_brief_invoices import RenewalBriefInvoices
    from ..models.renewal_brief_not_checked_item import RenewalBriefNotCheckedItem
    from ..models.renewal_brief_notice import RenewalBriefNotice
    from ..models.renewal_brief_price_increases_item import (
        RenewalBriefPriceIncreasesItem,
    )
    from ..models.renewal_brief_savings_item import RenewalBriefSavingsItem
    from ..models.renewal_brief_spend import RenewalBriefSpend
    from ..models.renewal_brief_termination_notices_item import (
        RenewalBriefTerminationNoticesItem,
    )
    from ..models.seat_review import SeatReview


T = TypeVar("T", bound="RenewalBrief")


@_attrs_define
class RenewalBrief:
    """
    Attributes:
        contract_id (Union[Unset, str]):
        title (Union[Unset, str]):
        supplier_name (Union[Unset, str]):
        status (Union[Unset, RenewalBriefStatus]):
        start_date (Union[Unset, str]):
        end_date (Union[Unset, str]):
        days_to_end (Union[Unset, float]):
        notice (Union[Unset, RenewalBriefNotice]):
        termination_notices (Union[Unset, List['RenewalBriefTerminationNoticesItem']]):
        spend (Union[Unset, RenewalBriefSpend]):
        commitments (Union[Unset, List['RenewalBriefCommitmentsItem']]):
        price_increases (Union[Unset, List['RenewalBriefPriceIncreasesItem']]):
        invoices (Union[Unset, RenewalBriefInvoices]):
        savings (Union[Unset, List['RenewalBriefSavingsItem']]):
        seats (Union[Unset, List['SeatReview']]):
        not_checked (Union[Unset, List['RenewalBriefNotCheckedItem']]):
    """

    contract_id: Union[Unset, str] = UNSET
    title: Union[Unset, str] = UNSET
    supplier_name: Union[Unset, str] = UNSET
    status: Union[Unset, RenewalBriefStatus] = UNSET
    start_date: Union[Unset, str] = UNSET
    end_date: Union[Unset, str] = UNSET
    days_to_end: Union[Unset, float] = UNSET
    notice: Union[Unset, "RenewalBriefNotice"] = UNSET
    termination_notices: Union[Unset, List["RenewalBriefTerminationNoticesItem"]] = (
        UNSET
    )
    spend: Union[Unset, "RenewalBriefSpend"] = UNSET
    commitments: Union[Unset, List["RenewalBriefCommitmentsItem"]] = UNSET
    price_increases: Union[Unset, List["RenewalBriefPriceIncreasesItem"]] = UNSET
    invoices: Union[Unset, "RenewalBriefInvoices"] = UNSET
    savings: Union[Unset, List["RenewalBriefSavingsItem"]] = UNSET
    seats: Union[Unset, List["SeatReview"]] = UNSET
    not_checked: Union[Unset, List["RenewalBriefNotCheckedItem"]] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        contract_id = self.contract_id

        title = self.title

        supplier_name = self.supplier_name

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        start_date = self.start_date

        end_date = self.end_date

        days_to_end = self.days_to_end

        notice: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.notice, Unset):
            notice = self.notice.to_dict()

        termination_notices: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.termination_notices, Unset):
            termination_notices = []
            for termination_notices_item_data in self.termination_notices:
                termination_notices_item = termination_notices_item_data.to_dict()
                termination_notices.append(termination_notices_item)

        spend: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.spend, Unset):
            spend = self.spend.to_dict()

        commitments: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.commitments, Unset):
            commitments = []
            for commitments_item_data in self.commitments:
                commitments_item = commitments_item_data.to_dict()
                commitments.append(commitments_item)

        price_increases: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.price_increases, Unset):
            price_increases = []
            for price_increases_item_data in self.price_increases:
                price_increases_item = price_increases_item_data.to_dict()
                price_increases.append(price_increases_item)

        invoices: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.invoices, Unset):
            invoices = self.invoices.to_dict()

        savings: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.savings, Unset):
            savings = []
            for savings_item_data in self.savings:
                savings_item = savings_item_data.to_dict()
                savings.append(savings_item)

        seats: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.seats, Unset):
            seats = []
            for seats_item_data in self.seats:
                seats_item = seats_item_data.to_dict()
                seats.append(seats_item)

        not_checked: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.not_checked, Unset):
            not_checked = []
            for not_checked_item_data in self.not_checked:
                not_checked_item = not_checked_item_data.to_dict()
                not_checked.append(not_checked_item)

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if title is not UNSET:
            field_dict["title"] = title
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name
        if status is not UNSET:
            field_dict["status"] = status
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if days_to_end is not UNSET:
            field_dict["daysToEnd"] = days_to_end
        if notice is not UNSET:
            field_dict["notice"] = notice
        if termination_notices is not UNSET:
            field_dict["terminationNotices"] = termination_notices
        if spend is not UNSET:
            field_dict["spend"] = spend
        if commitments is not UNSET:
            field_dict["commitments"] = commitments
        if price_increases is not UNSET:
            field_dict["priceIncreases"] = price_increases
        if invoices is not UNSET:
            field_dict["invoices"] = invoices
        if savings is not UNSET:
            field_dict["savings"] = savings
        if seats is not UNSET:
            field_dict["seats"] = seats
        if not_checked is not UNSET:
            field_dict["notChecked"] = not_checked

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.renewal_brief_commitments_item import RenewalBriefCommitmentsItem
        from ..models.renewal_brief_invoices import RenewalBriefInvoices
        from ..models.renewal_brief_not_checked_item import RenewalBriefNotCheckedItem
        from ..models.renewal_brief_notice import RenewalBriefNotice
        from ..models.renewal_brief_price_increases_item import (
            RenewalBriefPriceIncreasesItem,
        )
        from ..models.renewal_brief_savings_item import RenewalBriefSavingsItem
        from ..models.renewal_brief_spend import RenewalBriefSpend
        from ..models.renewal_brief_termination_notices_item import (
            RenewalBriefTerminationNoticesItem,
        )
        from ..models.seat_review import SeatReview

        d = src_dict.copy()
        contract_id = d.pop("contractId", UNSET)

        title = d.pop("title", UNSET)

        supplier_name = d.pop("supplierName", UNSET)

        _status = d.pop("status", UNSET)
        status: Union[Unset, RenewalBriefStatus]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_renewal_brief_status(_status)

        start_date = d.pop("startDate", UNSET)

        end_date = d.pop("endDate", UNSET)

        days_to_end = d.pop("daysToEnd", UNSET)

        _notice = d.pop("notice", UNSET)
        notice: Union[Unset, RenewalBriefNotice]
        if isinstance(_notice, Unset):
            notice = UNSET
        else:
            notice = RenewalBriefNotice.from_dict(_notice)

        termination_notices = []
        _termination_notices = d.pop("terminationNotices", UNSET)
        for termination_notices_item_data in _termination_notices or []:
            termination_notices_item = RenewalBriefTerminationNoticesItem.from_dict(
                termination_notices_item_data
            )

            termination_notices.append(termination_notices_item)

        _spend = d.pop("spend", UNSET)
        spend: Union[Unset, RenewalBriefSpend]
        if isinstance(_spend, Unset):
            spend = UNSET
        else:
            spend = RenewalBriefSpend.from_dict(_spend)

        commitments = []
        _commitments = d.pop("commitments", UNSET)
        for commitments_item_data in _commitments or []:
            commitments_item = RenewalBriefCommitmentsItem.from_dict(
                commitments_item_data
            )

            commitments.append(commitments_item)

        price_increases = []
        _price_increases = d.pop("priceIncreases", UNSET)
        for price_increases_item_data in _price_increases or []:
            price_increases_item = RenewalBriefPriceIncreasesItem.from_dict(
                price_increases_item_data
            )

            price_increases.append(price_increases_item)

        _invoices = d.pop("invoices", UNSET)
        invoices: Union[Unset, RenewalBriefInvoices]
        if isinstance(_invoices, Unset):
            invoices = UNSET
        else:
            invoices = RenewalBriefInvoices.from_dict(_invoices)

        savings = []
        _savings = d.pop("savings", UNSET)
        for savings_item_data in _savings or []:
            savings_item = RenewalBriefSavingsItem.from_dict(savings_item_data)

            savings.append(savings_item)

        seats = []
        _seats = d.pop("seats", UNSET)
        for seats_item_data in _seats or []:
            seats_item = SeatReview.from_dict(seats_item_data)

            seats.append(seats_item)

        not_checked = []
        _not_checked = d.pop("notChecked", UNSET)
        for not_checked_item_data in _not_checked or []:
            not_checked_item = RenewalBriefNotCheckedItem.from_dict(
                not_checked_item_data
            )

            not_checked.append(not_checked_item)

        renewal_brief = cls(
            contract_id=contract_id,
            title=title,
            supplier_name=supplier_name,
            status=status,
            start_date=start_date,
            end_date=end_date,
            days_to_end=days_to_end,
            notice=notice,
            termination_notices=termination_notices,
            spend=spend,
            commitments=commitments,
            price_increases=price_increases,
            invoices=invoices,
            savings=savings,
            seats=seats,
            not_checked=not_checked,
        )

        renewal_brief.additional_properties = d
        return renewal_brief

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
