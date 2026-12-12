from typing import Literal, Set, cast

SourcingAuctionShow = Literal["lead", "rank"]

SOURCING_AUCTION_SHOW_VALUES: Set[SourcingAuctionShow] = {
    "lead",
    "rank",
}


def check_sourcing_auction_show(value: str) -> SourcingAuctionShow:
    if value in SOURCING_AUCTION_SHOW_VALUES:
        return cast(SourcingAuctionShow, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SOURCING_AUCTION_SHOW_VALUES!r}"
    )
