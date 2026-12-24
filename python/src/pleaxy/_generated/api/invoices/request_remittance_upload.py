from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.request_remittance_upload_input import RequestRemittanceUploadInput
from ...models.request_remittance_upload_result import RequestRemittanceUploadResult
from ...types import Response


def _get_kwargs(
    invoice_id: str,
    *,
    body: RequestRemittanceUploadInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/invoices/{invoice_id}/remittance-upload".format(
            invoice_id=quote(str(invoice_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | RequestRemittanceUploadResult:
    if response.status_code == 200:
        response_200 = RequestRemittanceUploadResult.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | RequestRemittanceUploadResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RequestRemittanceUploadInput,
) -> Response[ApiError | RequestRemittanceUploadResult]:
    """[Buyer] A presigned URL to upload a proof of payment (a bank's transfer receipt) for an approved or
    paid invoice: { contentType: application/pdf|image/png|image/jpeg }. PUT the file to uploadUrl with
    that Content-Type within 5 minutes, up to maxBytes (10 MB), then send its fileId with SendRemittance
    or RecordPayment's remittance. An upload nothing attaches is deleted after a couple of days. Human
    session only.

    Args:
        invoice_id (str):
        body (RequestRemittanceUploadInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | RequestRemittanceUploadResult]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    invoice_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RequestRemittanceUploadInput,
) -> ApiError | RequestRemittanceUploadResult | None:
    """[Buyer] A presigned URL to upload a proof of payment (a bank's transfer receipt) for an approved or
    paid invoice: { contentType: application/pdf|image/png|image/jpeg }. PUT the file to uploadUrl with
    that Content-Type within 5 minutes, up to maxBytes (10 MB), then send its fileId with SendRemittance
    or RecordPayment's remittance. An upload nothing attaches is deleted after a couple of days. Human
    session only.

    Args:
        invoice_id (str):
        body (RequestRemittanceUploadInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | RequestRemittanceUploadResult
    """

    return sync_detailed(
        invoice_id=invoice_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RequestRemittanceUploadInput,
) -> Response[ApiError | RequestRemittanceUploadResult]:
    """[Buyer] A presigned URL to upload a proof of payment (a bank's transfer receipt) for an approved or
    paid invoice: { contentType: application/pdf|image/png|image/jpeg }. PUT the file to uploadUrl with
    that Content-Type within 5 minutes, up to maxBytes (10 MB), then send its fileId with SendRemittance
    or RecordPayment's remittance. An upload nothing attaches is deleted after a couple of days. Human
    session only.

    Args:
        invoice_id (str):
        body (RequestRemittanceUploadInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | RequestRemittanceUploadResult]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    invoice_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: RequestRemittanceUploadInput,
) -> ApiError | RequestRemittanceUploadResult | None:
    """[Buyer] A presigned URL to upload a proof of payment (a bank's transfer receipt) for an approved or
    paid invoice: { contentType: application/pdf|image/png|image/jpeg }. PUT the file to uploadUrl with
    that Content-Type within 5 minutes, up to maxBytes (10 MB), then send its fileId with SendRemittance
    or RecordPayment's remittance. An upload nothing attaches is deleted after a couple of days. Human
    session only.

    Args:
        invoice_id (str):
        body (RequestRemittanceUploadInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | RequestRemittanceUploadResult
    """

    return (
        await asyncio_detailed(
            invoice_id=invoice_id,
            client=client,
            body=body,
        )
    ).parsed
