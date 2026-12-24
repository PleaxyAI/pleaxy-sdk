from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.get_buyer_workspace_result import GetBuyerWorkspaceResult
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    lists: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["from"] = from_

    params["to"] = to

    params["lists"] = lists

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/buyer",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | GetBuyerWorkspaceResult:
    if response.status_code == 200:
        response_200 = GetBuyerWorkspaceResult.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | GetBuyerWorkspaceResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    lists: str | Unset = UNSET,
) -> Response[ApiError | GetBuyerWorkspaceResult]:
    """[Buyer] Get the buyer workspace snapshot - optionally scoped to a createdAt range via ?from=&to=.
    ?lists=none returns purchaseOrders and invoices empty, without reading them (page them with
    ListPurchaseOrdersPage and ListInvoicesPage), and the rest as usual. ?lists=active returns only the
    ones still in play - not canceled, closed, rejected or paid POs; unpaid invoices, and ones rejected
    in the last 30 days and not yet replaced - with recentPurchaseOrders and recentInvoices, the newest
    10 of each.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        lists (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | GetBuyerWorkspaceResult]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
        lists=lists,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    lists: str | Unset = UNSET,
) -> ApiError | GetBuyerWorkspaceResult | None:
    """[Buyer] Get the buyer workspace snapshot - optionally scoped to a createdAt range via ?from=&to=.
    ?lists=none returns purchaseOrders and invoices empty, without reading them (page them with
    ListPurchaseOrdersPage and ListInvoicesPage), and the rest as usual. ?lists=active returns only the
    ones still in play - not canceled, closed, rejected or paid POs; unpaid invoices, and ones rejected
    in the last 30 days and not yet replaced - with recentPurchaseOrders and recentInvoices, the newest
    10 of each.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        lists (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | GetBuyerWorkspaceResult
    """

    return sync_detailed(
        client=client,
        from_=from_,
        to=to,
        lists=lists,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    lists: str | Unset = UNSET,
) -> Response[ApiError | GetBuyerWorkspaceResult]:
    """[Buyer] Get the buyer workspace snapshot - optionally scoped to a createdAt range via ?from=&to=.
    ?lists=none returns purchaseOrders and invoices empty, without reading them (page them with
    ListPurchaseOrdersPage and ListInvoicesPage), and the rest as usual. ?lists=active returns only the
    ones still in play - not canceled, closed, rejected or paid POs; unpaid invoices, and ones rejected
    in the last 30 days and not yet replaced - with recentPurchaseOrders and recentInvoices, the newest
    10 of each.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        lists (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | GetBuyerWorkspaceResult]
    """

    kwargs = _get_kwargs(
        from_=from_,
        to=to,
        lists=lists,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    from_: str | Unset = UNSET,
    to: str | Unset = UNSET,
    lists: str | Unset = UNSET,
) -> ApiError | GetBuyerWorkspaceResult | None:
    """[Buyer] Get the buyer workspace snapshot - optionally scoped to a createdAt range via ?from=&to=.
    ?lists=none returns purchaseOrders and invoices empty, without reading them (page them with
    ListPurchaseOrdersPage and ListInvoicesPage), and the rest as usual. ?lists=active returns only the
    ones still in play - not canceled, closed, rejected or paid POs; unpaid invoices, and ones rejected
    in the last 30 days and not yet replaced - with recentPurchaseOrders and recentInvoices, the newest
    10 of each.

    Args:
        from_ (str | Unset):
        to (str | Unset):
        lists (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | GetBuyerWorkspaceResult
    """

    return (
        await asyncio_detailed(
            client=client,
            from_=from_,
            to=to,
            lists=lists,
        )
    ).parsed
