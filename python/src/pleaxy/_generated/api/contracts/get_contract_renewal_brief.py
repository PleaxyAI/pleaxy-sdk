from http import HTTPStatus
from typing import Any, Dict, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.renewal_brief import RenewalBrief
from ...types import Response


def _get_kwargs(
    contract_id: str,
) -> Dict[str, Any]:
    _kwargs: Dict[str, Any] = {
        "method": "get",
        "url": "/contracts/{contract_id}/renewal-brief".format(
            contract_id=contract_id,
        ),
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[RenewalBrief]:
    if response.status_code == 200:
        response_200 = RenewalBrief.from_dict(response.json())

        return response_200
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[RenewalBrief]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    contract_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[RenewalBrief]:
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
        Response[RenewalBrief]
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
    client: Union[AuthenticatedClient, Client],
) -> Optional[RenewalBrief]:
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
        RenewalBrief
    """

    return sync_detailed(
        contract_id=contract_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    contract_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Response[RenewalBrief]:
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
        Response[RenewalBrief]
    """

    kwargs = _get_kwargs(
        contract_id=contract_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    contract_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
) -> Optional[RenewalBrief]:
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
        RenewalBrief
    """

    return (
        await asyncio_detailed(
            contract_id=contract_id,
            client=client,
        )
    ).parsed
