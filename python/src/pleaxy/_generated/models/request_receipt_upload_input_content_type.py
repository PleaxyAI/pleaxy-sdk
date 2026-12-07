from typing import Literal, Set, cast

RequestReceiptUploadInputContentType = Literal[
    "application/pdf", "image/jpeg", "image/png"
]

REQUEST_RECEIPT_UPLOAD_INPUT_CONTENT_TYPE_VALUES: Set[
    RequestReceiptUploadInputContentType
] = {
    "application/pdf",
    "image/jpeg",
    "image/png",
}


def check_request_receipt_upload_input_content_type(
    value: str,
) -> RequestReceiptUploadInputContentType:
    if value in REQUEST_RECEIPT_UPLOAD_INPUT_CONTENT_TYPE_VALUES:
        return cast(RequestReceiptUploadInputContentType, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {REQUEST_RECEIPT_UPLOAD_INPUT_CONTENT_TYPE_VALUES!r}"
    )
