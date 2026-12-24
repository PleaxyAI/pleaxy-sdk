from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.renewal_brief import RenewalBrief
from ...types import Response


def _get_kwargs(
    contract_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/contracts/{contract_id}/renewal-brief".format(
            contract_id=quote(str(contract_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | RenewalBrief:
    if response.status_code == 200:
        response_200 = RenewalBrief.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | RenewalBrief]:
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
) -> Response[ApiError | RenewalBrief]:
    """[Buyer] What to know before renewing, renegotiating or giving notice on a contract: the last day to
    give notice and whether it renews by itself, spend against the cap and month by month for the last
    twelve months, minimum commitments, rates raised past the contract's yearly cap, invoices whose
    checks found something, money saved on its invoices per currency, seats paid for and unused, and
    clauses Pleaxy records but doesn't check. Facts Pleaxy computed, no AI.

    Args:
        contract_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | RenewalBrief]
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
) -> ApiError | RenewalBrief | None:
    """[Buyer] What to know before renewing, renegotiating or giving notice on a contract: the last day to
    give notice and whether it renews by itself, spend against the cap and month by month for the last
    twelve months, minimum commitments, rates raised past the contract's yearly cap, invoices whose
    checks found something, money saved on its invoices per currency, seats paid for and unused, and
    clauses Pleaxy records but doesn't check. Facts Pleaxy computed, no AI.

    Args:
        contract_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | RenewalBrief
    """

    return sync_detailed(
        contract_id=contract_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    contract_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | RenewalBrief]:
    """[Buyer] What to know before renewing, renegotiating or giving notice on a contract: the last day to
    give notice and whether it renews by itself, spend against the cap and month by month for the last
    twelve months, minimum commitments, rates raised past the contract's yearly cap, invoices whose
    checks found something, money saved on its invoices per currency, seats paid for and unused, and
    clauses Pleaxy records but doesn't check. Facts Pleaxy computed, no AI.

    Args:
        contract_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | RenewalBrief]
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
) -> ApiError | RenewalBrief | None:
    """[Buyer] What to know before renewing, renegotiating or giving notice on a contract: the last day to
    give notice and whether it renews by itself, spend against the cap and month by month for the last
    twelve months, minimum commitments, rates raised past the contract's yearly cap, invoices whose
    checks found something, money saved on its invoices per currency, seats paid for and unused, and
    clauses Pleaxy records but doesn't check. Facts Pleaxy computed, no AI.

    Args:
        contract_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | RenewalBrief
    """

    return (
        await asyncio_detailed(
            contract_id=contract_id,
            client=client,
        )
    ).parsed
