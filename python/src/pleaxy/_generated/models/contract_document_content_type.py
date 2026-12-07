from typing import Literal, Set, cast

ContractDocumentContentType = Literal["image/jpeg", "image/png"]

CONTRACT_DOCUMENT_CONTENT_TYPE_VALUES: Set[ContractDocumentContentType] = {
    "image/jpeg",
    "image/png",
}


def check_contract_document_content_type(value: str) -> ContractDocumentContentType:
    if value in CONTRACT_DOCUMENT_CONTENT_TYPE_VALUES:
        return cast(ContractDocumentContentType, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {CONTRACT_DOCUMENT_CONTENT_TYPE_VALUES!r}"
    )
