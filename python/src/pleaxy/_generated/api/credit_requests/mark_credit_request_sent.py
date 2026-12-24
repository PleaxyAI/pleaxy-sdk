from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.mark_credit_request_sent_result import MarkCreditRequestSentResult
from ...models.mark_requested_input import MarkRequestedInput
from ...types import Response


def _get_kwargs(
    credit_request_id: str,
    *,
    body: MarkRequestedInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/credit-requests/{credit_request_id}/requested".format(
            credit_request_id=quote(str(credit_request_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | MarkCreditRequestSentResult:
    if response.status_code == 201:
        response_201 = MarkCreditRequestSentResult.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | MarkCreditRequestSentResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    credit_request_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MarkRequestedInput,
) -> Response[ApiError | MarkCreditRequestSentResult]:
    """[Buyer] Record that you sent a draft to the supplier, on requestedOn (today when left out).

    Args:
        credit_request_id (str):
        body (MarkRequestedInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | MarkCreditRequestSentResult]
    """

    kwargs = _get_kwargs(
        credit_request_id=credit_request_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    credit_request_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MarkRequestedInput,
) -> ApiError | MarkCreditRequestSentResult | None:
    """[Buyer] Record that you sent a draft to the supplier, on requestedOn (today when left out).

    Args:
        credit_request_id (str):
        body (MarkRequestedInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | MarkCreditRequestSentResult
    """

    return sync_detailed(
        credit_request_id=credit_request_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    credit_request_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MarkRequestedInput,
) -> Response[ApiError | MarkCreditRequestSentResult]:
    """[Buyer] Record that you sent a draft to the supplier, on requestedOn (today when left out).

    Args:
        credit_request_id (str):
        body (MarkRequestedInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | MarkCreditRequestSentResult]
    """

    kwargs = _get_kwargs(
        credit_request_id=credit_request_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    credit_request_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: MarkRequestedInput,
) -> ApiError | MarkCreditRequestSentResult | None:
    """[Buyer] Record that you sent a draft to the supplier, on requestedOn (today when left out).

    Args:
        credit_request_id (str):
        body (MarkRequestedInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | MarkCreditRequestSentResult
    """

    return (
        await asyncio_detailed(
            credit_request_id=credit_request_id,
            client=client,
            body=body,
        )
    ).parsed
