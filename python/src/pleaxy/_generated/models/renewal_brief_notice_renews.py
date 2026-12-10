from typing import Literal, Set, cast

RenewalBriefNoticeRenews = Literal["auto", "ends", "unstated"]

RENEWAL_BRIEF_NOTICE_RENEWS_VALUES: Set[RenewalBriefNoticeRenews] = {
    "auto",
    "ends",
    "unstated",
}


def check_renewal_brief_notice_renews(value: str) -> RenewalBriefNoticeRenews:
    if value in RENEWAL_BRIEF_NOTICE_RENEWS_VALUES:
        return cast(RenewalBriefNoticeRenews, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RENEWAL_BRIEF_NOTICE_RENEWS_VALUES!r}"
    )
