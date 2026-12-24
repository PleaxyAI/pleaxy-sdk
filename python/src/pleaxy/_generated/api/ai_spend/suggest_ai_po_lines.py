from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.ai_po_line_suggestions import AiPoLineSuggestions
from ...models.api_error import ApiError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    invoicer_id: str | Unset = UNSET,
    period: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["invoicerId"] = invoicer_id

    params["period"] = period

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/ai-spend/po-lines",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AiPoLineSuggestions | ApiError:
    if response.status_code == 200:
        response_200 = AiPoLineSuggestions.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AiPoLineSuggestions | ApiError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    invoicer_id: str | Unset = UNSET,
    period: str | Unset = UNSET,
) -> Response[AiPoLineSuggestions | ApiError]:
    """[Buyer] Purchase order lines for one invoicer's AI usage in a period (default the last closed
    month): one per model and meter, last month's volume rounded up, priced at the active contract
    term's rate (or its discount off list), else the list price today, else what the month was billed at
    - with priceSource saying which. Nothing is saved: the order form or the Assistant raises the PO.
    'view' on purchase orders.

    Args:
        invoicer_id (str | Unset):
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiPoLineSuggestions | ApiError]
    """

    kwargs = _get_kwargs(
        invoicer_id=invoicer_id,
        period=period,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    invoicer_id: str | Unset = UNSET,
    period: str | Unset = UNSET,
) -> AiPoLineSuggestions | ApiError | None:
    """[Buyer] Purchase order lines for one invoicer's AI usage in a period (default the last closed
    month): one per model and meter, last month's volume rounded up, priced at the active contract
    term's rate (or its discount off list), else the list price today, else what the month was billed at
    - with priceSource saying which. Nothing is saved: the order form or the Assistant raises the PO.
    'view' on purchase orders.

    Args:
        invoicer_id (str | Unset):
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiPoLineSuggestions | ApiError
    """

    return sync_detailed(
        client=client,
        invoicer_id=invoicer_id,
        period=period,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    invoicer_id: str | Unset = UNSET,
    period: str | Unset = UNSET,
) -> Response[AiPoLineSuggestions | ApiError]:
    """[Buyer] Purchase order lines for one invoicer's AI usage in a period (default the last closed
    month): one per model and meter, last month's volume rounded up, priced at the active contract
    term's rate (or its discount off list), else the list price today, else what the month was billed at
    - with priceSource saying which. Nothing is saved: the order form or the Assistant raises the PO.
    'view' on purchase orders.

    Args:
        invoicer_id (str | Unset):
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiPoLineSuggestions | ApiError]
    """

    kwargs = _get_kwargs(
        invoicer_id=invoicer_id,
        period=period,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    invoicer_id: str | Unset = UNSET,
    period: str | Unset = UNSET,
) -> AiPoLineSuggestions | ApiError | None:
    """[Buyer] Purchase order lines for one invoicer's AI usage in a period (default the last closed
    month): one per model and meter, last month's volume rounded up, priced at the active contract
    term's rate (or its discount off list), else the list price today, else what the month was billed at
    - with priceSource saying which. Nothing is saved: the order form or the Assistant raises the PO.
    'view' on purchase orders.

    Args:
        invoicer_id (str | Unset):
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiPoLineSuggestions | ApiError
    """

    return (
        await asyncio_detailed(
            client=client,
            invoicer_id=invoicer_id,
            period=period,
        )
    ).parsed
