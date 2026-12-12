from typing import Literal, Set, cast

SourcingAuctionBoardState = Literal["ended", "live", "scheduled"]

SOURCING_AUCTION_BOARD_STATE_VALUES: Set[SourcingAuctionBoardState] = {
    "ended",
    "live",
    "scheduled",
}


def check_sourcing_auction_board_state(value: str) -> SourcingAuctionBoardState:
    if value in SOURCING_AUCTION_BOARD_STATE_VALUES:
        return cast(SourcingAuctionBoardState, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SOURCING_AUCTION_BOARD_STATE_VALUES!r}"
    )
