from typing import Literal, Set, cast

RenewalBriefNotCheckedItemKind = Literal[
    "credit",
    "discount",
    "early_payment_discount",
    "minimum_commitment",
    "other",
    "payment_terms",
    "price_increase",
    "renewal",
    "termination",
    "tiered_pricing",
]

RENEWAL_BRIEF_NOT_CHECKED_ITEM_KIND_VALUES: Set[RenewalBriefNotCheckedItemKind] = {
    "credit",
    "discount",
    "early_payment_discount",
    "minimum_commitment",
    "other",
    "payment_terms",
    "price_increase",
    "renewal",
    "termination",
    "tiered_pricing",
}


def check_renewal_brief_not_checked_item_kind(
    value: str,
) -> RenewalBriefNotCheckedItemKind:
    if value in RENEWAL_BRIEF_NOT_CHECKED_ITEM_KIND_VALUES:
        return cast(RenewalBriefNotCheckedItemKind, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {RENEWAL_BRIEF_NOT_CHECKED_ITEM_KIND_VALUES!r}"
    )
