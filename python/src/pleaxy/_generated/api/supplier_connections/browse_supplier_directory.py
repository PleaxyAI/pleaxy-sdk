from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.supplier_directory_page import SupplierDirectoryPage
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    offset: str | Unset = UNSET,
    verified: str | Unset = UNSET,
    country: str | Unset = UNSET,
    segment: str | Unset = UNSET,
    category: str | Unset = UNSET,
    q: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["offset"] = offset

    params["verified"] = verified

    params["country"] = country

    params["segment"] = segment

    params["category"] = category

    params["q"] = q

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/supplier-connections/directory/browse",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | SupplierDirectoryPage:
    if response.status_code == 200:
        response_200 = SupplierDirectoryPage.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | SupplierDirectoryPage]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    offset: str | Unset = UNSET,
    verified: str | Unset = UNSET,
    country: str | Unset = UNSET,
    segment: str | Unset = UNSET,
    category: str | Unset = UNSET,
    q: str | Unset = UNSET,
) -> Response[ApiError | SupplierDirectoryPage]:
    """[Buyer] Browse the suppliers that chose to be found on Pleaxy, to find one you don't work with yet:
    all of them, or by `category` (a Pleaxy category id such as `software`), by `segment` (a two-digit
    UN standard code such as `43`; a category's suppliers are found under its segments too) by `q`, part
    of a name or of what it sells (name matches first), by `country` (an ISO code one of its listed
    regions covers) and with `verified=true` only those Pleaxy confirmed. Each has its listed regions
    with the `directoryId` it is invited by in Pleaxy, the `countries` they cover, what it says it
    sells, `verified` when Pleaxy confirmed who it is, `sponsored` when it pays to be shown first, and
    `connectionId` when it is already one of your suppliers. Up to 3 sponsored suppliers that match come
    first, then A to Z; 60 companies a page, the next from `nextOffset`; `total` counts every match.
    Never a contact email. Everything a supplier lists is its own claim unless `verified`

    Args:
        offset (str | Unset):
        verified (str | Unset):
        country (str | Unset):
        segment (str | Unset):
        category (str | Unset):
        q (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | SupplierDirectoryPage]
    """

    kwargs = _get_kwargs(
        offset=offset,
        verified=verified,
        country=country,
        segment=segment,
        category=category,
        q=q,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    offset: str | Unset = UNSET,
    verified: str | Unset = UNSET,
    country: str | Unset = UNSET,
    segment: str | Unset = UNSET,
    category: str | Unset = UNSET,
    q: str | Unset = UNSET,
) -> ApiError | SupplierDirectoryPage | None:
    """[Buyer] Browse the suppliers that chose to be found on Pleaxy, to find one you don't work with yet:
    all of them, or by `category` (a Pleaxy category id such as `software`), by `segment` (a two-digit
    UN standard code such as `43`; a category's suppliers are found under its segments too) by `q`, part
    of a name or of what it sells (name matches first), by `country` (an ISO code one of its listed
    regions covers) and with `verified=true` only those Pleaxy confirmed. Each has its listed regions
    with the `directoryId` it is invited by in Pleaxy, the `countries` they cover, what it says it
    sells, `verified` when Pleaxy confirmed who it is, `sponsored` when it pays to be shown first, and
    `connectionId` when it is already one of your suppliers. Up to 3 sponsored suppliers that match come
    first, then A to Z; 60 companies a page, the next from `nextOffset`; `total` counts every match.
    Never a contact email. Everything a supplier lists is its own claim unless `verified`

    Args:
        offset (str | Unset):
        verified (str | Unset):
        country (str | Unset):
        segment (str | Unset):
        category (str | Unset):
        q (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | SupplierDirectoryPage
    """

    return sync_detailed(
        client=client,
        offset=offset,
        verified=verified,
        country=country,
        segment=segment,
        category=category,
        q=q,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    offset: str | Unset = UNSET,
    verified: str | Unset = UNSET,
    country: str | Unset = UNSET,
    segment: str | Unset = UNSET,
    category: str | Unset = UNSET,
    q: str | Unset = UNSET,
) -> Response[ApiError | SupplierDirectoryPage]:
    """[Buyer] Browse the suppliers that chose to be found on Pleaxy, to find one you don't work with yet:
    all of them, or by `category` (a Pleaxy category id such as `software`), by `segment` (a two-digit
    UN standard code such as `43`; a category's suppliers are found under its segments too) by `q`, part
    of a name or of what it sells (name matches first), by `country` (an ISO code one of its listed
    regions covers) and with `verified=true` only those Pleaxy confirmed. Each has its listed regions
    with the `directoryId` it is invited by in Pleaxy, the `countries` they cover, what it says it
    sells, `verified` when Pleaxy confirmed who it is, `sponsored` when it pays to be shown first, and
    `connectionId` when it is already one of your suppliers. Up to 3 sponsored suppliers that match come
    first, then A to Z; 60 companies a page, the next from `nextOffset`; `total` counts every match.
    Never a contact email. Everything a supplier lists is its own claim unless `verified`

    Args:
        offset (str | Unset):
        verified (str | Unset):
        country (str | Unset):
        segment (str | Unset):
        category (str | Unset):
        q (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | SupplierDirectoryPage]
    """

    kwargs = _get_kwargs(
        offset=offset,
        verified=verified,
        country=country,
        segment=segment,
        category=category,
        q=q,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    offset: str | Unset = UNSET,
    verified: str | Unset = UNSET,
    country: str | Unset = UNSET,
    segment: str | Unset = UNSET,
    category: str | Unset = UNSET,
    q: str | Unset = UNSET,
) -> ApiError | SupplierDirectoryPage | None:
    """[Buyer] Browse the suppliers that chose to be found on Pleaxy, to find one you don't work with yet:
    all of them, or by `category` (a Pleaxy category id such as `software`), by `segment` (a two-digit
    UN standard code such as `43`; a category's suppliers are found under its segments too) by `q`, part
    of a name or of what it sells (name matches first), by `country` (an ISO code one of its listed
    regions covers) and with `verified=true` only those Pleaxy confirmed. Each has its listed regions
    with the `directoryId` it is invited by in Pleaxy, the `countries` they cover, what it says it
    sells, `verified` when Pleaxy confirmed who it is, `sponsored` when it pays to be shown first, and
    `connectionId` when it is already one of your suppliers. Up to 3 sponsored suppliers that match come
    first, then A to Z; 60 companies a page, the next from `nextOffset`; `total` counts every match.
    Never a contact email. Everything a supplier lists is its own claim unless `verified`

    Args:
        offset (str | Unset):
        verified (str | Unset):
        country (str | Unset):
        segment (str | Unset):
        category (str | Unset):
        q (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | SupplierDirectoryPage
    """

    return (
        await asyncio_detailed(
            client=client,
            offset=offset,
            verified=verified,
            country=country,
            segment=segment,
            category=category,
            q=q,
        )
    ).parsed
