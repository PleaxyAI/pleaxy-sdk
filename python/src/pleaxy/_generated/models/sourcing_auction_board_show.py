from typing import Literal, Set, cast

SourcingAuctionBoardShow = Literal["lead", "rank"]

SOURCING_AUCTION_BOARD_SHOW_VALUES: Set[SourcingAuctionBoardShow] = {
    "lead",
    "rank",
}


def check_sourcing_auction_board_show(value: str) -> SourcingAuctionBoardShow:
    if value in SOURCING_AUCTION_BOARD_SHOW_VALUES:
        return cast(SourcingAuctionBoardShow, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SOURCING_AUCTION_BOARD_SHOW_VALUES!r}"
    )
