from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.recheck_contract_invoices_result import RecheckContractInvoicesResult
from ...types import Response


def _get_kwargs(
    contract_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/contracts/{contract_id}/recheck".format(
            contract_id=quote(str(contract_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | RecheckContractInvoicesResult:
    if response.status_code == 201:
        response_201 = RecheckContractInvoicesResult.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | RecheckContractInvoicesResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    contract_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | RecheckContractInvoicesResult]:
    """[Buyer] Check again every invoice checked against this contract that nobody approved, rejected or
    paid, against the terms as they now stand - releasing one held only for what no longer breaks.
    Returns the compliance history and how many invoices were checked again or couldn't be.

    Args:
        contract_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | RecheckContractInvoicesResult]
    """

    kwargs = _get_kwargs(
        contract_id=contract_id,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    contract_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | RecheckContractInvoicesResult | None:
    """[Buyer] Check again every invoice checked against this contract that nobody approved, rejected or
    paid, against the terms as they now stand - releasing one held only for what no longer breaks.
    Returns the compliance history and how many invoices were checked again or couldn't be.

    Args:
        contract_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | RecheckContractInvoicesResult
    """

    return sync_detailed(
        contract_id=contract_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    contract_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | RecheckContractInvoicesResult]:
    """[Buyer] Check again every invoice checked against this contract that nobody approved, rejected or
    paid, against the terms as they now stand - releasing one held only for what no longer breaks.
    Returns the compliance history and how many invoices were checked again or couldn't be.

    Args:
        contract_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | RecheckContractInvoicesResult]
    """

    kwargs = _get_kwargs(
        contract_id=contract_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    contract_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | RecheckContractInvoicesResult | None:
    """[Buyer] Check again every invoice checked against this contract that nobody approved, rejected or
    paid, against the terms as they now stand - releasing one held only for what no longer breaks.
    Returns the compliance history and how many invoices were checked again or couldn't be.

    Args:
        contract_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | RecheckContractInvoicesResult
    """

    return (
        await asyncio_detailed(
            contract_id=contract_id,
            client=client,
        )
    ).parsed
