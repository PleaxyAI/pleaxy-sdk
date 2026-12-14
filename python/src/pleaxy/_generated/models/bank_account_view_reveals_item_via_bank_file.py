from typing import Literal, Set, cast

BankAccountViewRevealsItemViaBankFile = Literal["nacha", "pain001"]

BANK_ACCOUNT_VIEW_REVEALS_ITEM_VIA_BANK_FILE_VALUES: Set[
    BankAccountViewRevealsItemViaBankFile
] = {
    "nacha",
    "pain001",
}


def check_bank_account_view_reveals_item_via_bank_file(
    value: str,
) -> BankAccountViewRevealsItemViaBankFile:
    if value in BANK_ACCOUNT_VIEW_REVEALS_ITEM_VIA_BANK_FILE_VALUES:
        return cast(BankAccountViewRevealsItemViaBankFile, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {BANK_ACCOUNT_VIEW_REVEALS_ITEM_VIA_BANK_FILE_VALUES!r}"
    )
