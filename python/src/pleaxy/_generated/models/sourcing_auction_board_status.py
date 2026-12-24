from typing import Literal, cast

SourcingAuctionBoardStatus = Literal["awarded", "canceled", "closed", "draft", "open"]

SOURCING_AUCTION_BOARD_STATUS_VALUES: set[SourcingAuctionBoardStatus] = {
    "awarded",
    "canceled",
    "closed",
    "draft",
    "open",
}


def check_sourcing_auction_board_status(value: str) -> SourcingAuctionBoardStatus:
    if value in SOURCING_AUCTION_BOARD_STATUS_VALUES:
        return cast(SourcingAuctionBoardStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SOURCING_AUCTION_BOARD_STATUS_VALUES!r}"
    )
