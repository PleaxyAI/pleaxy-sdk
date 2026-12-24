from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.ai_spend_check_response import AiSpendCheckResponse
from ...models.api_error import ApiError
from ...models.check_ai_spend_input import CheckAiSpendInput
from ...types import Response


def _get_kwargs(
    *,
    body: CheckAiSpendInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/ai-spend/check",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AiSpendCheckResponse | ApiError:
    if response.status_code == 200:
        response_200 = AiSpendCheckResponse.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AiSpendCheckResponse | ApiError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CheckAiSpendInput,
) -> Response[AiSpendCheckResponse | ApiError]:
    """[Buyer] Whether the period's AI forecast for an invoicer, a purchase order or a cost center fits
    what its open purchase order lines (and the cost center's budget) have left: fits, over, no_po or
    no_budget. Nothing is saved and nothing blocks. Name at least one of invoicerId, costCenter and
    poId. 'view' on suppliers or on invoices.

    Args:
        body (CheckAiSpendInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiSpendCheckResponse | ApiError]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CheckAiSpendInput,
) -> AiSpendCheckResponse | ApiError | None:
    """[Buyer] Whether the period's AI forecast for an invoicer, a purchase order or a cost center fits
    what its open purchase order lines (and the cost center's budget) have left: fits, over, no_po or
    no_budget. Nothing is saved and nothing blocks. Name at least one of invoicerId, costCenter and
    poId. 'view' on suppliers or on invoices.

    Args:
        body (CheckAiSpendInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiSpendCheckResponse | ApiError
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CheckAiSpendInput,
) -> Response[AiSpendCheckResponse | ApiError]:
    """[Buyer] Whether the period's AI forecast for an invoicer, a purchase order or a cost center fits
    what its open purchase order lines (and the cost center's budget) have left: fits, over, no_po or
    no_budget. Nothing is saved and nothing blocks. Name at least one of invoicerId, costCenter and
    poId. 'view' on suppliers or on invoices.

    Args:
        body (CheckAiSpendInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiSpendCheckResponse | ApiError]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CheckAiSpendInput,
) -> AiSpendCheckResponse | ApiError | None:
    """[Buyer] Whether the period's AI forecast for an invoicer, a purchase order or a cost center fits
    what its open purchase order lines (and the cost center's budget) have left: fits, over, no_po or
    no_budget. Nothing is saved and nothing blocks. Name at least one of invoicerId, costCenter and
    poId. 'view' on suppliers or on invoices.

    Args:
        body (CheckAiSpendInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiSpendCheckResponse | ApiError
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
