from typing import Literal, Set, cast

PaymentHistoryEntryBankFile = Literal["nacha", "pain001"]

PAYMENT_HISTORY_ENTRY_BANK_FILE_VALUES: Set[PaymentHistoryEntryBankFile] = {
    "nacha",
    "pain001",
}


def check_payment_history_entry_bank_file(value: str) -> PaymentHistoryEntryBankFile:
    if value in PAYMENT_HISTORY_ENTRY_BANK_FILE_VALUES:
        return cast(PaymentHistoryEntryBankFile, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {PAYMENT_HISTORY_ENTRY_BANK_FILE_VALUES!r}"
    )
