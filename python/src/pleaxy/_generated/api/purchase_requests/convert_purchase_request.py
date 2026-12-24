from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.convert_purchase_request_input import ConvertPurchaseRequestInput
from ...models.convert_purchase_request_result import ConvertPurchaseRequestResult
from ...types import Response


def _get_kwargs(
    request_id: str,
    *,
    body: ConvertPurchaseRequestInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/purchase-requests/{request_id}/convert".format(
            request_id=quote(str(request_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | ConvertPurchaseRequestResult:
    if response.status_code == 201:
        response_201 = ConvertPurchaseRequestResult.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | ConvertPurchaseRequestResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    request_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ConvertPurchaseRequestInput,
) -> Response[ApiError | ConvertPurchaseRequestResult]:
    """[Buyer] Order an approved request: a purchase order from its lines, supplier, cost center, GL
    account and quote, each overridable. Within what was approved it keeps the request's approval.

    Args:
        request_id (str):
        body (ConvertPurchaseRequestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ConvertPurchaseRequestResult]
    """

    kwargs = _get_kwargs(
        request_id=request_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    request_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ConvertPurchaseRequestInput,
) -> ApiError | ConvertPurchaseRequestResult | None:
    """[Buyer] Order an approved request: a purchase order from its lines, supplier, cost center, GL
    account and quote, each overridable. Within what was approved it keeps the request's approval.

    Args:
        request_id (str):
        body (ConvertPurchaseRequestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ConvertPurchaseRequestResult
    """

    return sync_detailed(
        request_id=request_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    request_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ConvertPurchaseRequestInput,
) -> Response[ApiError | ConvertPurchaseRequestResult]:
    """[Buyer] Order an approved request: a purchase order from its lines, supplier, cost center, GL
    account and quote, each overridable. Within what was approved it keeps the request's approval.

    Args:
        request_id (str):
        body (ConvertPurchaseRequestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | ConvertPurchaseRequestResult]
    """

    kwargs = _get_kwargs(
        request_id=request_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    request_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ConvertPurchaseRequestInput,
) -> ApiError | ConvertPurchaseRequestResult | None:
    """[Buyer] Order an approved request: a purchase order from its lines, supplier, cost center, GL
    account and quote, each overridable. Within what was approved it keeps the request's approval.

    Args:
        request_id (str):
        body (ConvertPurchaseRequestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | ConvertPurchaseRequestResult
    """

    return (
        await asyncio_detailed(
            request_id=request_id,
            client=client,
            body=body,
        )
    ).parsed
