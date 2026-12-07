from http import HTTPStatus
from typing import Any, Dict, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_credit_request_input import CreateCreditRequestInput
from ...models.create_credit_request_result import CreateCreditRequestResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateCreditRequestInput,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Dict[str, Any]:
    headers: Dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: Dict[str, Any] = {
        "method": "post",
        "url": "/credit-requests",
    }

    _body = body.to_dict()

    _kwargs["json"] = _body
    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[CreateCreditRequestResult]:
    if response.status_code == 201:
        response_201 = CreateCreditRequestResult.from_dict(response.json())

        return response_201
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[CreateCreditRequestResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: CreateCreditRequestInput,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Response[CreateCreditRequestResult]:
    """[Buyer] Draft a credit request to one supplier from a saved billing audit: its listed findings to
    recover, not already in another request, with the contract clauses behind them. 409 when there are
    none.

    Args:
        idempotency_key (Union[Unset, str]):
        body (CreateCreditRequestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateCreditRequestResult]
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
    client: Union[AuthenticatedClient, Client],
    body: CreateCreditRequestInput,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Optional[CreateCreditRequestResult]:
    """[Buyer] Draft a credit request to one supplier from a saved billing audit: its listed findings to
    recover, not already in another request, with the contract clauses behind them. 409 when there are
    none.

    Args:
        idempotency_key (Union[Unset, str]):
        body (CreateCreditRequestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateCreditRequestResult
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: Union[AuthenticatedClient, Client],
    body: CreateCreditRequestInput,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Response[CreateCreditRequestResult]:
    """[Buyer] Draft a credit request to one supplier from a saved billing audit: its listed findings to
    recover, not already in another request, with the contract clauses behind them. 409 when there are
    none.

    Args:
        idempotency_key (Union[Unset, str]):
        body (CreateCreditRequestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[CreateCreditRequestResult]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: Union[AuthenticatedClient, Client],
    body: CreateCreditRequestInput,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Optional[CreateCreditRequestResult]:
    """[Buyer] Draft a credit request to one supplier from a saved billing audit: its listed findings to
    recover, not already in another request, with the contract clauses behind them. 409 when there are
    none.

    Args:
        idempotency_key (Union[Unset, str]):
        body (CreateCreditRequestInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        CreateCreditRequestResult
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
