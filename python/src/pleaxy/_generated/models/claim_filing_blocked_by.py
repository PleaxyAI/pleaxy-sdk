from typing import Literal, Set, cast

ClaimFilingBlockedBy = Literal["email_off", "no_channel"]

CLAIM_FILING_BLOCKED_BY_VALUES: Set[ClaimFilingBlockedBy] = {
    "email_off",
    "no_channel",
}


def check_claim_filing_blocked_by(value: str) -> ClaimFilingBlockedBy:
    if value in CLAIM_FILING_BLOCKED_BY_VALUES:
        return cast(ClaimFilingBlockedBy, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CLAIM_FILING_BLOCKED_BY_VALUES!r}"
    )
