from typing import Literal, Set, cast

SupplierBankAccountRevealsItemViaBankFile = Literal["nacha", "pain001"]

SUPPLIER_BANK_ACCOUNT_REVEALS_ITEM_VIA_BANK_FILE_VALUES: Set[
    SupplierBankAccountRevealsItemViaBankFile
] = {
    "nacha",
    "pain001",
}


def check_supplier_bank_account_reveals_item_via_bank_file(
    value: str,
) -> SupplierBankAccountRevealsItemViaBankFile:
    if value in SUPPLIER_BANK_ACCOUNT_REVEALS_ITEM_VIA_BANK_FILE_VALUES:
        return cast(SupplierBankAccountRevealsItemViaBankFile, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {SUPPLIER_BANK_ACCOUNT_REVEALS_ITEM_VIA_BANK_FILE_VALUES!r}"
    )
