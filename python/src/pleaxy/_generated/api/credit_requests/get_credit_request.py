from http import HTTPStatus
from typing import Any, Dict, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.get_credit_request_result import GetCreditRequestResult
from ...types import Response


def _get_kwargs(
    credit_request_id: str,
) -> Dict[str, Any]:
    _kwargs: Dict[str, Any] = {
        "method": "get",
        "url": "/credit-requests/{credit_request_id}".format(
            credit_request_id=credit_request_id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[GetCreditRequestResult]:
    if response.status_code == 200:
        response_200 = GetCreditRequestResult.from_dict(response.json())

        return response_200
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[GetCreditRequestResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    credit_request_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[GetCreditRequestResult]:
    """[Buyer] One credit request, with the credit notes that could answer it while it waits for the
    supplier. For one that stands for an amount held back on an invoice: `hold`, what is still held back
    and what closing the request would take; and while it is a draft, `filing`, how Pleaxy could send it
    (SendCreditRequest).

    Args:
        credit_request_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetCreditRequestResult]
    """

    kwargs = _get_kwargs(
        credit_request_id=credit_request_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    credit_request_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[GetCreditRequestResult]:
    """[Buyer] One credit request, with the credit notes that could answer it while it waits for the
    supplier. For one that stands for an amount held back on an invoice: `hold`, what is still held back
    and what closing the request would take; and while it is a draft, `filing`, how Pleaxy could send it
    (SendCreditRequest).

    Args:
        credit_request_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetCreditRequestResult
    """

    return sync_detailed(
        credit_request_id=credit_request_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    credit_request_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[GetCreditRequestResult]:
    """[Buyer] One credit request, with the credit notes that could answer it while it waits for the
    supplier. For one that stands for an amount held back on an invoice: `hold`, what is still held back
    and what closing the request would take; and while it is a draft, `filing`, how Pleaxy could send it
    (SendCreditRequest).

    Args:
        credit_request_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[GetCreditRequestResult]
    """

    kwargs = _get_kwargs(
        credit_request_id=credit_request_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    credit_request_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[GetCreditRequestResult]:
    """[Buyer] One credit request, with the credit notes that could answer it while it waits for the
    supplier. For one that stands for an amount held back on an invoice: `hold`, what is still held back
    and what closing the request would take; and while it is a draft, `filing`, how Pleaxy could send it
    (SendCreditRequest).

    Args:
        credit_request_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        GetCreditRequestResult
    """

    return (
        await asyncio_detailed(
            credit_request_id=credit_request_id,
            client=client,
        )
    ).parsed
