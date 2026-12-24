from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.ai_usage_lines_page import AiUsageLinesPage
from ...models.api_error import ApiError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    period: str | Unset = UNSET,
    invoicer_id: str | Unset = UNSET,
    vendor: str | Unset = UNSET,
    model: str | Unset = UNSET,
    cost_center: str | Unset = UNSET,
    limit: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["period"] = period

    params["invoicerId"] = invoicer_id

    params["vendor"] = vendor

    params["model"] = model

    params["costCenter"] = cost_center

    params["limit"] = limit

    params["cursor"] = cursor

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/ai-spend/lines",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AiUsageLinesPage | ApiError:
    if response.status_code == 200:
        response_200 = AiUsageLinesPage.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AiUsageLinesPage | ApiError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    period: str | Unset = UNSET,
    invoicer_id: str | Unset = UNSET,
    vendor: str | Unset = UNSET,
    model: str | Unset = UNSET,
    cost_center: str | Unset = UNSET,
    limit: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Response[AiUsageLinesPage | ApiError]:
    """[Buyer] The normalised AI usage lines behind the figures, newest day first, one page at a time
    (limit 1-500, default 100; pass nextCursor back as cursor). Filter by invoicerId, vendor, model or
    costCenter. Unmapped usage types keep their raw names with vendor unknown. 'view' on suppliers or on
    invoices.

    Args:
        period (str | Unset):
        invoicer_id (str | Unset):
        vendor (str | Unset):
        model (str | Unset):
        cost_center (str | Unset):
        limit (str | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiUsageLinesPage | ApiError]
    """

    kwargs = _get_kwargs(
        period=period,
        invoicer_id=invoicer_id,
        vendor=vendor,
        model=model,
        cost_center=cost_center,
        limit=limit,
        cursor=cursor,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    period: str | Unset = UNSET,
    invoicer_id: str | Unset = UNSET,
    vendor: str | Unset = UNSET,
    model: str | Unset = UNSET,
    cost_center: str | Unset = UNSET,
    limit: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> AiUsageLinesPage | ApiError | None:
    """[Buyer] The normalised AI usage lines behind the figures, newest day first, one page at a time
    (limit 1-500, default 100; pass nextCursor back as cursor). Filter by invoicerId, vendor, model or
    costCenter. Unmapped usage types keep their raw names with vendor unknown. 'view' on suppliers or on
    invoices.

    Args:
        period (str | Unset):
        invoicer_id (str | Unset):
        vendor (str | Unset):
        model (str | Unset):
        cost_center (str | Unset):
        limit (str | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiUsageLinesPage | ApiError
    """

    return sync_detailed(
        client=client,
        period=period,
        invoicer_id=invoicer_id,
        vendor=vendor,
        model=model,
        cost_center=cost_center,
        limit=limit,
        cursor=cursor,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    period: str | Unset = UNSET,
    invoicer_id: str | Unset = UNSET,
    vendor: str | Unset = UNSET,
    model: str | Unset = UNSET,
    cost_center: str | Unset = UNSET,
    limit: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> Response[AiUsageLinesPage | ApiError]:
    """[Buyer] The normalised AI usage lines behind the figures, newest day first, one page at a time
    (limit 1-500, default 100; pass nextCursor back as cursor). Filter by invoicerId, vendor, model or
    costCenter. Unmapped usage types keep their raw names with vendor unknown. 'view' on suppliers or on
    invoices.

    Args:
        period (str | Unset):
        invoicer_id (str | Unset):
        vendor (str | Unset):
        model (str | Unset):
        cost_center (str | Unset):
        limit (str | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiUsageLinesPage | ApiError]
    """

    kwargs = _get_kwargs(
        period=period,
        invoicer_id=invoicer_id,
        vendor=vendor,
        model=model,
        cost_center=cost_center,
        limit=limit,
        cursor=cursor,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    period: str | Unset = UNSET,
    invoicer_id: str | Unset = UNSET,
    vendor: str | Unset = UNSET,
    model: str | Unset = UNSET,
    cost_center: str | Unset = UNSET,
    limit: str | Unset = UNSET,
    cursor: str | Unset = UNSET,
) -> AiUsageLinesPage | ApiError | None:
    """[Buyer] The normalised AI usage lines behind the figures, newest day first, one page at a time
    (limit 1-500, default 100; pass nextCursor back as cursor). Filter by invoicerId, vendor, model or
    costCenter. Unmapped usage types keep their raw names with vendor unknown. 'view' on suppliers or on
    invoices.

    Args:
        period (str | Unset):
        invoicer_id (str | Unset):
        vendor (str | Unset):
        model (str | Unset):
        cost_center (str | Unset):
        limit (str | Unset):
        cursor (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiUsageLinesPage | ApiError
    """

    return (
        await asyncio_detailed(
            client=client,
            period=period,
            invoicer_id=invoicer_id,
            vendor=vendor,
            model=model,
            cost_center=cost_center,
            limit=limit,
            cursor=cursor,
        )
    ).parsed
