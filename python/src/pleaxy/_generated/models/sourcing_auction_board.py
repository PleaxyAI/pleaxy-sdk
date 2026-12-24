from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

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
        rfq_id (str | Unset):
        title (str | Unset):
        status (SourcingAuctionBoardStatus | Unset):
        currency (str | Unset):
        round_ (float | Unset):
        state (SourcingAuctionBoardState | Unset):
        starts_at (str | Unset):
        ends_at (str | Unset):
        scheduled_end_at (str | Unset):
        extensions (float | Unset):
        min_decrement_pct (float | Unset):
        extend_minutes (float | Unset):
        show (SourcingAuctionBoardShow | Unset):
        bidders (list[SourcingAuctionBidder] | Unset):
        opening_lowest (float | None | Unset):
        lowest (float | None | Unset):
        savings (float | None | Unset):
        savings_pct (float | None | Unset):
        bids (list[SourcingAuctionBoardBidsItem] | Unset):
    """

    rfq_id: str | Unset = UNSET
    title: str | Unset = UNSET
    status: SourcingAuctionBoardStatus | Unset = UNSET
    currency: str | Unset = UNSET
    round_: float | Unset = UNSET
    state: SourcingAuctionBoardState | Unset = UNSET
    starts_at: str | Unset = UNSET
    ends_at: str | Unset = UNSET
    scheduled_end_at: str | Unset = UNSET
    extensions: float | Unset = UNSET
    min_decrement_pct: float | Unset = UNSET
    extend_minutes: float | Unset = UNSET
    show: SourcingAuctionBoardShow | Unset = UNSET
    bidders: list[SourcingAuctionBidder] | Unset = UNSET
    opening_lowest: float | None | Unset = UNSET
    lowest: float | None | Unset = UNSET
    savings: float | None | Unset = UNSET
    savings_pct: float | None | Unset = UNSET
    bids: list[SourcingAuctionBoardBidsItem] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        rfq_id = self.rfq_id

        title = self.title

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        currency = self.currency

        round_ = self.round_

        state: str | Unset = UNSET
        if not isinstance(self.state, Unset):
            state = self.state

        starts_at = self.starts_at

        ends_at = self.ends_at

        scheduled_end_at = self.scheduled_end_at

        extensions = self.extensions

        min_decrement_pct = self.min_decrement_pct

        extend_minutes = self.extend_minutes

        show: str | Unset = UNSET
        if not isinstance(self.show, Unset):
            show = self.show

        bidders: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bidders, Unset):
            bidders = []
            for bidders_item_data in self.bidders:
                bidders_item = bidders_item_data.to_dict()
                bidders.append(bidders_item)

        opening_lowest: float | None | Unset
        if isinstance(self.opening_lowest, Unset):
            opening_lowest = UNSET
        else:
            opening_lowest = self.opening_lowest

        lowest: float | None | Unset
        if isinstance(self.lowest, Unset):
            lowest = UNSET
        else:
            lowest = self.lowest

        savings: float | None | Unset
        if isinstance(self.savings, Unset):
            savings = UNSET
        else:
            savings = self.savings

        savings_pct: float | None | Unset
        if isinstance(self.savings_pct, Unset):
            savings_pct = UNSET
        else:
            savings_pct = self.savings_pct

        bids: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.bids, Unset):
            bids = []
            for bids_item_data in self.bids:
                bids_item = bids_item_data.to_dict()
                bids.append(bids_item)

        field_dict: dict[str, Any] = {}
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
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sourcing_auction_bidder import SourcingAuctionBidder
        from ..models.sourcing_auction_board_bids_item import (
            SourcingAuctionBoardBidsItem,
        )

        d = dict(src_dict)
        rfq_id = d.pop("rfqId", UNSET)

        title = d.pop("title", UNSET)

        _status = d.pop("status", UNSET)
        status: SourcingAuctionBoardStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_sourcing_auction_board_status(_status)

        currency = d.pop("currency", UNSET)

        round_ = d.pop("round", UNSET)

        _state = d.pop("state", UNSET)
        state: SourcingAuctionBoardState | Unset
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
        show: SourcingAuctionBoardShow | Unset
        if isinstance(_show, Unset):
            show = UNSET
        else:
            show = check_sourcing_auction_board_show(_show)

        _bidders = d.pop("bidders", UNSET)
        bidders: list[SourcingAuctionBidder] | Unset = UNSET
        if _bidders is not UNSET:
            bidders = []
            for bidders_item_data in _bidders:
                bidders_item = SourcingAuctionBidder.from_dict(bidders_item_data)

                bidders.append(bidders_item)

        def _parse_opening_lowest(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        opening_lowest = _parse_opening_lowest(d.pop("openingLowest", UNSET))

        def _parse_lowest(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        lowest = _parse_lowest(d.pop("lowest", UNSET))

        def _parse_savings(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        savings = _parse_savings(d.pop("savings", UNSET))

        def _parse_savings_pct(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        savings_pct = _parse_savings_pct(d.pop("savingsPct", UNSET))

        _bids = d.pop("bids", UNSET)
        bids: list[SourcingAuctionBoardBidsItem] | Unset = UNSET
        if _bids is not UNSET:
            bids = []
            for bids_item_data in _bids:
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
