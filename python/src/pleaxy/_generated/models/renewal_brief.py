from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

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
        contract_id (str | Unset):
        title (str | Unset):
        supplier_name (str | Unset):
        status (RenewalBriefStatus | Unset):
        start_date (str | Unset):
        end_date (str | Unset):
        days_to_end (float | Unset):
        notice (RenewalBriefNotice | Unset):
        termination_notices (list[RenewalBriefTerminationNoticesItem] | Unset):
        spend (RenewalBriefSpend | Unset):
        commitments (list[RenewalBriefCommitmentsItem] | Unset):
        price_increases (list[RenewalBriefPriceIncreasesItem] | Unset):
        invoices (RenewalBriefInvoices | Unset):
        savings (list[RenewalBriefSavingsItem] | Unset):
        seats (list[SeatReview] | Unset):
        not_checked (list[RenewalBriefNotCheckedItem] | Unset):
    """

    contract_id: str | Unset = UNSET
    title: str | Unset = UNSET
    supplier_name: str | Unset = UNSET
    status: RenewalBriefStatus | Unset = UNSET
    start_date: str | Unset = UNSET
    end_date: str | Unset = UNSET
    days_to_end: float | Unset = UNSET
    notice: RenewalBriefNotice | Unset = UNSET
    termination_notices: list[RenewalBriefTerminationNoticesItem] | Unset = UNSET
    spend: RenewalBriefSpend | Unset = UNSET
    commitments: list[RenewalBriefCommitmentsItem] | Unset = UNSET
    price_increases: list[RenewalBriefPriceIncreasesItem] | Unset = UNSET
    invoices: RenewalBriefInvoices | Unset = UNSET
    savings: list[RenewalBriefSavingsItem] | Unset = UNSET
    seats: list[SeatReview] | Unset = UNSET
    not_checked: list[RenewalBriefNotCheckedItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        contract_id = self.contract_id

        title = self.title

        supplier_name = self.supplier_name

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        start_date = self.start_date

        end_date = self.end_date

        days_to_end = self.days_to_end

        notice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.notice, Unset):
            notice = self.notice.to_dict()

        termination_notices: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.termination_notices, Unset):
            termination_notices = []
            for termination_notices_item_data in self.termination_notices:
                termination_notices_item = termination_notices_item_data.to_dict()
                termination_notices.append(termination_notices_item)

        spend: dict[str, Any] | Unset = UNSET
        if not isinstance(self.spend, Unset):
            spend = self.spend.to_dict()

        commitments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.commitments, Unset):
            commitments = []
            for commitments_item_data in self.commitments:
                commitments_item = commitments_item_data.to_dict()
                commitments.append(commitments_item)

        price_increases: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.price_increases, Unset):
            price_increases = []
            for price_increases_item_data in self.price_increases:
                price_increases_item = price_increases_item_data.to_dict()
                price_increases.append(price_increases_item)

        invoices: dict[str, Any] | Unset = UNSET
        if not isinstance(self.invoices, Unset):
            invoices = self.invoices.to_dict()

        savings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.savings, Unset):
            savings = []
            for savings_item_data in self.savings:
                savings_item = savings_item_data.to_dict()
                savings.append(savings_item)

        seats: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.seats, Unset):
            seats = []
            for seats_item_data in self.seats:
                seats_item = seats_item_data.to_dict()
                seats.append(seats_item)

        not_checked: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.not_checked, Unset):
            not_checked = []
            for not_checked_item_data in self.not_checked:
                not_checked_item = not_checked_item_data.to_dict()
                not_checked.append(not_checked_item)

        field_dict: dict[str, Any] = {}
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
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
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

        d = dict(src_dict)
        contract_id = d.pop("contractId", UNSET)

        title = d.pop("title", UNSET)

        supplier_name = d.pop("supplierName", UNSET)

        _status = d.pop("status", UNSET)
        status: RenewalBriefStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_renewal_brief_status(_status)

        start_date = d.pop("startDate", UNSET)

        end_date = d.pop("endDate", UNSET)

        days_to_end = d.pop("daysToEnd", UNSET)

        _notice = d.pop("notice", UNSET)
        notice: RenewalBriefNotice | Unset
        if isinstance(_notice, Unset):
            notice = UNSET
        else:
            notice = RenewalBriefNotice.from_dict(_notice)

        _termination_notices = d.pop("terminationNotices", UNSET)
        termination_notices: list[RenewalBriefTerminationNoticesItem] | Unset = UNSET
        if _termination_notices is not UNSET:
            termination_notices = []
            for termination_notices_item_data in _termination_notices:
                termination_notices_item = RenewalBriefTerminationNoticesItem.from_dict(
                    termination_notices_item_data
                )

                termination_notices.append(termination_notices_item)

        _spend = d.pop("spend", UNSET)
        spend: RenewalBriefSpend | Unset
        if isinstance(_spend, Unset):
            spend = UNSET
        else:
            spend = RenewalBriefSpend.from_dict(_spend)

        _commitments = d.pop("commitments", UNSET)
        commitments: list[RenewalBriefCommitmentsItem] | Unset = UNSET
        if _commitments is not UNSET:
            commitments = []
            for commitments_item_data in _commitments:
                commitments_item = RenewalBriefCommitmentsItem.from_dict(
                    commitments_item_data
                )

                commitments.append(commitments_item)

        _price_increases = d.pop("priceIncreases", UNSET)
        price_increases: list[RenewalBriefPriceIncreasesItem] | Unset = UNSET
        if _price_increases is not UNSET:
            price_increases = []
            for price_increases_item_data in _price_increases:
                price_increases_item = RenewalBriefPriceIncreasesItem.from_dict(
                    price_increases_item_data
                )

                price_increases.append(price_increases_item)

        _invoices = d.pop("invoices", UNSET)
        invoices: RenewalBriefInvoices | Unset
        if isinstance(_invoices, Unset):
            invoices = UNSET
        else:
            invoices = RenewalBriefInvoices.from_dict(_invoices)

        _savings = d.pop("savings", UNSET)
        savings: list[RenewalBriefSavingsItem] | Unset = UNSET
        if _savings is not UNSET:
            savings = []
            for savings_item_data in _savings:
                savings_item = RenewalBriefSavingsItem.from_dict(savings_item_data)

                savings.append(savings_item)

        _seats = d.pop("seats", UNSET)
        seats: list[SeatReview] | Unset = UNSET
        if _seats is not UNSET:
            seats = []
            for seats_item_data in _seats:
                seats_item = SeatReview.from_dict(seats_item_data)

                seats.append(seats_item)

        _not_checked = d.pop("notChecked", UNSET)
        not_checked: list[RenewalBriefNotCheckedItem] | Unset = UNSET
        if _not_checked is not UNSET:
            not_checked = []
            for not_checked_item_data in _not_checked:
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
