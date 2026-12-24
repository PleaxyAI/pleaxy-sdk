from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.buyer_sourcing_event_view import BuyerSourcingEventView
from ...models.create_sourcing_event_input import CreateSourcingEventInput
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateSourcingEventInput,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/sourcing-events",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | BuyerSourcingEventView:
    if response.status_code == 201:
        response_201 = BuyerSourcingEventView.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | BuyerSourcingEventView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateSourcingEventInput,
    idempotency_key: str | Unset = UNSET,
) -> Response[ApiError | BuyerSourcingEventView]:
    """[Buyer] Start an RFQ as a draft: blank, or `{ fromRequestId }` from an approved request with no
    order, whose lines, cost center, GL account, needed-by and files are copied (the request moves to
    `sourcing`)

    Args:
        idempotency_key (str | Unset):
        body (CreateSourcingEventInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | BuyerSourcingEventView]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateSourcingEventInput,
    idempotency_key: str | Unset = UNSET,
) -> ApiError | BuyerSourcingEventView | None:
    """[Buyer] Start an RFQ as a draft: blank, or `{ fromRequestId }` from an approved request with no
    order, whose lines, cost center, GL account, needed-by and files are copied (the request moves to
    `sourcing`)

    Args:
        idempotency_key (str | Unset):
        body (CreateSourcingEventInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | BuyerSourcingEventView
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateSourcingEventInput,
    idempotency_key: str | Unset = UNSET,
) -> Response[ApiError | BuyerSourcingEventView]:
    """[Buyer] Start an RFQ as a draft: blank, or `{ fromRequestId }` from an approved request with no
    order, whose lines, cost center, GL account, needed-by and files are copied (the request moves to
    `sourcing`)

    Args:
        idempotency_key (str | Unset):
        body (CreateSourcingEventInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | BuyerSourcingEventView]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateSourcingEventInput,
    idempotency_key: str | Unset = UNSET,
) -> ApiError | BuyerSourcingEventView | None:
    """[Buyer] Start an RFQ as a draft: blank, or `{ fromRequestId }` from an approved request with no
    order, whose lines, cost center, GL account, needed-by and files are copied (the request moves to
    `sourcing`)

    Args:
        idempotency_key (str | Unset):
        body (CreateSourcingEventInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | BuyerSourcingEventView
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
