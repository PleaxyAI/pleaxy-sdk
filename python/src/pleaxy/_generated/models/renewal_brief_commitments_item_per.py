from typing import Literal, Set, cast

RenewalBriefCommitmentsItemPer = Literal["month", "quarter", "term", "year"]

RENEWAL_BRIEF_COMMITMENTS_ITEM_PER_VALUES: Set[RenewalBriefCommitmentsItemPer] = {
    "month",
    "quarter",
    "term",
    "year",
}


def check_renewal_brief_commitments_item_per(
    value: str,
) -> RenewalBriefCommitmentsItemPer:
    if value in RENEWAL_BRIEF_COMMITMENTS_ITEM_PER_VALUES:
        return cast(RenewalBriefCommitmentsItemPer, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RENEWAL_BRIEF_COMMITMENTS_ITEM_PER_VALUES!r}"
    )
