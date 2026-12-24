from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.sourcing_auction_board import SourcingAuctionBoard
from ...types import UNSET, Response, Unset


def _get_kwargs(
    rfq_id: str,
    *,
    round_: float | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["round"] = round_

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/sourcing-events/{rfq_id}/auction".format(
            rfq_id=quote(str(rfq_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | SourcingAuctionBoard:
    if response.status_code == 200:
        response_200 = SourcingAuctionBoard.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | SourcingAuctionBoard]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    rfq_id: str,
    *,
    client: AuthenticatedClient | Client,
    round_: float | Unset = UNSET,
) -> Response[ApiError | SourcingAuctionBoard]:
    """[Buyer] The board of a round run as a reverse auction: the bidders by rank with their opening and
    standing totals, what the bidding took off the lowest opening total, when it ends (a late bid moves
    the end) and every bid in order. `?round=n` shows an earlier auction (default the latest). An
    auction whose end passed is closed by this read

    Args:
        rfq_id (str):
        round_ (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | SourcingAuctionBoard]
    """

    kwargs = _get_kwargs(
        rfq_id=rfq_id,
        round_=round_,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    rfq_id: str,
    *,
    client: AuthenticatedClient | Client,
    round_: float | Unset = UNSET,
) -> ApiError | SourcingAuctionBoard | None:
    """[Buyer] The board of a round run as a reverse auction: the bidders by rank with their opening and
    standing totals, what the bidding took off the lowest opening total, when it ends (a late bid moves
    the end) and every bid in order. `?round=n` shows an earlier auction (default the latest). An
    auction whose end passed is closed by this read

    Args:
        rfq_id (str):
        round_ (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | SourcingAuctionBoard
    """

    return sync_detailed(
        rfq_id=rfq_id,
        client=client,
        round_=round_,
    ).parsed


async def asyncio_detailed(
    rfq_id: str,
    *,
    client: AuthenticatedClient | Client,
    round_: float | Unset = UNSET,
) -> Response[ApiError | SourcingAuctionBoard]:
    """[Buyer] The board of a round run as a reverse auction: the bidders by rank with their opening and
    standing totals, what the bidding took off the lowest opening total, when it ends (a late bid moves
    the end) and every bid in order. `?round=n` shows an earlier auction (default the latest). An
    auction whose end passed is closed by this read

    Args:
        rfq_id (str):
        round_ (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | SourcingAuctionBoard]
    """

    kwargs = _get_kwargs(
        rfq_id=rfq_id,
        round_=round_,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    rfq_id: str,
    *,
    client: AuthenticatedClient | Client,
    round_: float | Unset = UNSET,
) -> ApiError | SourcingAuctionBoard | None:
    """[Buyer] The board of a round run as a reverse auction: the bidders by rank with their opening and
    standing totals, what the bidding took off the lowest opening total, when it ends (a late bid moves
    the end) and every bid in order. `?round=n` shows an earlier auction (default the latest). An
    auction whose end passed is closed by this read

    Args:
        rfq_id (str):
        round_ (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | SourcingAuctionBoard
    """

    return (
        await asyncio_detailed(
            rfq_id=rfq_id,
            client=client,
            round_=round_,
        )
    ).parsed
