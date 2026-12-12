from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.sourcing_auction_board_show import (
    SourcingAuctionBoardShow,
    check_sourcing_auction_board_show,
)
from ..models.sourcing_auction_board_state import (
    SourcingAuctionBoardState,
    check_sourcing_auction_board_state,
)
from ..models.sourcing_auction_board_status import (
    SourcingAuctionBoardStatus,
    check_sourcing_auction_board_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sourcing_auction_bidder import SourcingAuctionBidder
    from ..models.sourcing_auction_board_bids_item import SourcingAuctionBoardBidsItem


T = TypeVar("T", bound="SourcingAuctionBoard")


@_attrs_define
class SourcingAuctionBoard:
    """
    Attributes:
        rfq_id (Union[Unset, str]):
        title (Union[Unset, str]):
        status (Union[Unset, SourcingAuctionBoardStatus]):
        currency (Union[Unset, str]):
        round_ (Union[Unset, float]):
        state (Union[Unset, SourcingAuctionBoardState]):
        starts_at (Union[Unset, str]):
        ends_at (Union[Unset, str]):
        scheduled_end_at (Union[Unset, str]):
        extensions (Union[Unset, float]):
        min_decrement_pct (Union[Unset, float]):
        extend_minutes (Union[Unset, float]):
        show (Union[Unset, SourcingAuctionBoardShow]):
        bidders (Union[Unset, List['SourcingAuctionBidder']]):
        opening_lowest (Union[None, Unset, float]):
        lowest (Union[None, Unset, float]):
        savings (Union[None, Unset, float]):
        savings_pct (Union[None, Unset, float]):
        bids (Union[Unset, List['SourcingAuctionBoardBidsItem']]):
    """

    rfq_id: Union[Unset, str] = UNSET
    title: Union[Unset, str] = UNSET
    status: Union[Unset, SourcingAuctionBoardStatus] = UNSET
    currency: Union[Unset, str] = UNSET
    round_: Union[Unset, float] = UNSET
    state: Union[Unset, SourcingAuctionBoardState] = UNSET
    starts_at: Union[Unset, str] = UNSET
    ends_at: Union[Unset, str] = UNSET
    scheduled_end_at: Union[Unset, str] = UNSET
    extensions: Union[Unset, float] = UNSET
    min_decrement_pct: Union[Unset, float] = UNSET
    extend_minutes: Union[Unset, float] = UNSET
    show: Union[Unset, SourcingAuctionBoardShow] = UNSET
    bidders: Union[Unset, List["SourcingAuctionBidder"]] = UNSET
    opening_lowest: Union[None, Unset, float] = UNSET
    lowest: Union[None, Unset, float] = UNSET
    savings: Union[None, Unset, float] = UNSET
    savings_pct: Union[None, Unset, float] = UNSET
    bids: Union[Unset, List["SourcingAuctionBoardBidsItem"]] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        rfq_id = self.rfq_id

        title = self.title

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        currency = self.currency

        round_ = self.round_

        state: Union[Unset, str] = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        starts_at = self.starts_at

        ends_at = self.ends_at

        scheduled_end_at = self.scheduled_end_at

        extensions = self.extensions

        min_decrement_pct = self.min_decrement_pct

        extend_minutes = self.extend_minutes

        show: Union[Unset, str] = UNSET
        if not isinstance(self.show, Unset):
            show = self.show

        bidders: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.bidders, Unset):
            bidders = []
            for bidders_item_data in self.bidders:
                bidders_item = bidders_item_data.to_dict()
                bidders.append(bidders_item)

        opening_lowest: Union[None, Unset, float]
        if isinstance(self.opening_lowest, Unset):
            opening_lowest = UNSET
        else:
            opening_lowest = self.opening_lowest

        lowest: Union[None, Unset, float]
        if isinstance(self.lowest, Unset):
            lowest = UNSET
        else:
            lowest = self.lowest

        savings: Union[None, Unset, float]
        if isinstance(self.savings, Unset):
            savings = UNSET
        else:
            savings = self.savings

        savings_pct: Union[None, Unset, float]
        if isinstance(self.savings_pct, Unset):
            savings_pct = UNSET
        else:
            savings_pct = self.savings_pct

        bids: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.bids, Unset):
            bids = []
            for bids_item_data in self.bids:
                bids_item = bids_item_data.to_dict()
                bids.append(bids_item)

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if rfq_id is not UNSET:
            field_dict["rfqId"] = rfq_id
        if title is not UNSET:
            field_dict["title"] = title
        if status is not UNSET:
            field_dict["status"] = status
        if currency is not UNSET:
            field_dict["currency"] = currency
        if round_ is not UNSET:
            field_dict["round"] = round_
        if state is not UNSET:
            field_dict["state"] = state
        if starts_at is not UNSET:
            field_dict["startsAt"] = starts_at
        if ends_at is not UNSET:
            field_dict["endsAt"] = ends_at
        if scheduled_end_at is not UNSET:
            field_dict["scheduledEndAt"] = scheduled_end_at
        if extensions is not UNSET:
            field_dict["extensions"] = extensions
        if min_decrement_pct is not UNSET:
            field_dict["minDecrementPct"] = min_decrement_pct
        if extend_minutes is not UNSET:
            field_dict["extendMinutes"] = extend_minutes
        if show is not UNSET:
            field_dict["show"] = show
        if bidders is not UNSET:
            field_dict["bidders"] = bidders
        if opening_lowest is not UNSET:
            field_dict["openingLowest"] = opening_lowest
        if lowest is not UNSET:
            field_dict["lowest"] = lowest
        if savings is not UNSET:
            field_dict["savings"] = savings
        if savings_pct is not UNSET:
            field_dict["savingsPct"] = savings_pct
        if bids is not UNSET:
            field_dict["bids"] = bids

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.sourcing_auction_bidder import SourcingAuctionBidder
        from ..models.sourcing_auction_board_bids_item import (
            SourcingAuctionBoardBidsItem,
        )

        d = src_dict.copy()
        rfq_id = d.pop("rfqId", UNSET)

        title = d.pop("title", UNSET)

        _status = d.pop("status", UNSET)
        status: Union[Unset, SourcingAuctionBoardStatus]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_sourcing_auction_board_status(_status)

        currency = d.pop("currency", UNSET)

        round_ = d.pop("round", UNSET)

        _state = d.pop("state", UNSET)
        state: Union[Unset, SourcingAuctionBoardState]
        if isinstance(_state, Unset):
            state = UNSET
        else:
            state = check_sourcing_auction_board_state(_state)

        starts_at = d.pop("startsAt", UNSET)

        ends_at = d.pop("endsAt", UNSET)

        scheduled_end_at = d.pop("scheduledEndAt", UNSET)

        extensions = d.pop("extensions", UNSET)

        min_decrement_pct = d.pop("minDecrementPct", UNSET)

        extend_minutes = d.pop("extendMinutes", UNSET)

        _show = d.pop("show", UNSET)
        show: Union[Unset, SourcingAuctionBoardShow]
        if isinstance(_show, Unset):
            show = UNSET
        else:
            show = check_sourcing_auction_board_show(_show)

        bidders = []
        _bidders = d.pop("bidders", UNSET)
        for bidders_item_data in _bidders or []:
            bidders_item = SourcingAuctionBidder.from_dict(bidders_item_data)

            bidders.append(bidders_item)

        def _parse_opening_lowest(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        opening_lowest = _parse_opening_lowest(d.pop("openingLowest", UNSET))

        def _parse_lowest(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        lowest = _parse_lowest(d.pop("lowest", UNSET))

        def _parse_savings(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        savings = _parse_savings(d.pop("savings", UNSET))

        def _parse_savings_pct(data: object) -> Union[None, Unset, float]:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(Union[None, Unset, float], data)

        savings_pct = _parse_savings_pct(d.pop("savingsPct", UNSET))

        bids = []
        _bids = d.pop("bids", UNSET)
        for bids_item_data in _bids or []:
            bids_item = SourcingAuctionBoardBidsItem.from_dict(bids_item_data)

            bids.append(bids_item)

        sourcing_auction_board = cls(
            rfq_id=rfq_id,
            title=title,
            status=status,
            currency=currency,
            round_=round_,
            state=state,
            starts_at=starts_at,
            ends_at=ends_at,
            scheduled_end_at=scheduled_end_at,
            extensions=extensions,
            min_decrement_pct=min_decrement_pct,
            extend_minutes=extend_minutes,
            show=show,
            bidders=bidders,
            opening_lowest=opening_lowest,
            lowest=lowest,
            savings=savings,
            savings_pct=savings_pct,
            bids=bids,
        )

        sourcing_auction_board.additional_properties = d
        return sourcing_auction_board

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
