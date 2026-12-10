from typing import Literal, Set, cast

RenewalBriefStatus = Literal["active", "draft", "expired", "terminated"]

RENEWAL_BRIEF_STATUS_VALUES: Set[RenewalBriefStatus] = {
    "active",
    "draft",
    "expired",
    "terminated",
}


def check_renewal_brief_status(value: str) -> RenewalBriefStatus:
    if value in RENEWAL_BRIEF_STATUS_VALUES:
        return cast(RenewalBriefStatus, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RENEWAL_BRIEF_STATUS_VALUES!r}"
    )
