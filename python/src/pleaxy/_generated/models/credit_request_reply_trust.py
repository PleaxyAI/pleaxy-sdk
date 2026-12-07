from typing import Literal, Set, cast

CreditRequestReplyTrust = Literal["unverified", "verified"]

CREDIT_REQUEST_REPLY_TRUST_VALUES: Set[CreditRequestReplyTrust] = {
    "unverified",
    "verified",
}


def check_credit_request_reply_trust(value: str) -> CreditRequestReplyTrust:
    if value in CREDIT_REQUEST_REPLY_TRUST_VALUES:
        return cast(CreditRequestReplyTrust, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CREDIT_REQUEST_REPLY_TRUST_VALUES!r}"
    )
