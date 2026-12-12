from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sourcing_auction_show import (
    SourcingAuctionShow,
    check_sourcing_auction_show,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sourcing_auction_opening_totals import SourcingAuctionOpeningTotals


T = TypeVar("T", bound="SourcingAuction")


@_attrs_define
class SourcingAuction:
    """
    Attributes:
        starts_at (Union[Unset, str]):
        min_decrement_pct (Union[Unset, float]):
        extend_minutes (Union[Unset, float]):
        show (Union[Unset, SourcingAuctionShow]):
        scheduled_end_at (Union[Unset, str]):
        extensions (Union[Unset, float]):
        opening_totals (Union[Unset, SourcingAuctionOpeningTotals]):
    """

    starts_at: Union[Unset, str] = UNSET
    min_decrement_pct: Union[Unset, float] = UNSET
    extend_minutes: Union[Unset, float] = UNSET
    show: Union[Unset, SourcingAuctionShow] = UNSET
    scheduled_end_at: Union[Unset, str] = UNSET
    extensions: Union[Unset, float] = UNSET
    opening_totals: Union[Unset, "SourcingAuctionOpeningTotals"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        starts_at = self.starts_at

        min_decrement_pct = self.min_decrement_pct

        extend_minutes = self.extend_minutes

        show: Union[Unset, str] = UNSET
        if not isinstance(self.show, Unset):
            show = self.show

        scheduled_end_at = self.scheduled_end_at

        extensions = self.extensions

        opening_totals: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.opening_totals, Unset):
            opening_totals = self.opening_totals.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if starts_at is not UNSET:
            field_dict["startsAt"] = starts_at
        if min_decrement_pct is not UNSET:
            field_dict["minDecrementPct"] = min_decrement_pct
        if extend_minutes is not UNSET:
            field_dict["extendMinutes"] = extend_minutes
        if show is not UNSET:
            field_dict["show"] = show
        if scheduled_end_at is not UNSET:
            field_dict["scheduledEndAt"] = scheduled_end_at
        if extensions is not UNSET:
            field_dict["extensions"] = extensions
        if opening_totals is not UNSET:
            field_dict["openingTotals"] = opening_totals

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.sourcing_auction_opening_totals import (
            SourcingAuctionOpeningTotals,
        )

        d = src_dict.copy()
        starts_at = d.pop("startsAt", UNSET)

        min_decrement_pct = d.pop("minDecrementPct", UNSET)

        extend_minutes = d.pop("extendMinutes", UNSET)

        _show = d.pop("show", UNSET)
        show: Union[Unset, SourcingAuctionShow]
        if isinstance(_show, Unset):
            show = UNSET
        else:
            show = check_sourcing_auction_show(_show)

        scheduled_end_at = d.pop("scheduledEndAt", UNSET)

        extensions = d.pop("extensions", UNSET)

        _opening_totals = d.pop("openingTotals", UNSET)
        opening_totals: Union[Unset, SourcingAuctionOpeningTotals]
        if isinstance(_opening_totals, Unset):
            opening_totals = UNSET
        else:
            opening_totals = SourcingAuctionOpeningTotals.from_dict(_opening_totals)

        sourcing_auction = cls(
            starts_at=starts_at,
            min_decrement_pct=min_decrement_pct,
            extend_minutes=extend_minutes,
            show=show,
            scheduled_end_at=scheduled_end_at,
            extensions=extensions,
            opening_totals=opening_totals,
        )

        sourcing_auction.additional_properties = d
        return sourcing_auction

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
