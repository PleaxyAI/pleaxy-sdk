from http import HTTPStatus
from typing import Any, Dict, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.sourcing_auction_board import SourcingAuctionBoard
from ...types import UNSET, Response, Unset


def _get_kwargs(
    rfq_id: str,
    *,
    round_: Union[Unset, float] = UNSET,
) -> Dict[str, Any]:
    params: Dict[str, Any] = {}

    params["round"] = round_

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: Dict[str, Any] = {
        "method": "get",
        "url": "/sourcing-events/{rfq_id}/auction".format(
            rfq_id=rfq_id,
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[SourcingAuctionBoard]:
    if response.status_code == 200:
        response_200 = SourcingAuctionBoard.from_dict(response.json())

        return response_200
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[SourcingAuctionBoard]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    rfq_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    round_: Union[Unset, float] = UNSET,
) -> Response[SourcingAuctionBoard]:
    """[Buyer] The board of a round run as a reverse auction: the bidders by rank with their opening and
    standing totals, what the bidding took off the lowest opening total, when it ends (a late bid moves
    the end) and every bid in order. `?round=n` shows an earlier auction (default the latest). An
    auction whose end passed is closed by this read

    Args:
        rfq_id (str):
        round_ (Union[Unset, float]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SourcingAuctionBoard]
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
    client: Union[AuthenticatedClient, Client],
    round_: Union[Unset, float] = UNSET,
) -> Optional[SourcingAuctionBoard]:
    """[Buyer] The board of a round run as a reverse auction: the bidders by rank with their opening and
    standing totals, what the bidding took off the lowest opening total, when it ends (a late bid moves
    the end) and every bid in order. `?round=n` shows an earlier auction (default the latest). An
    auction whose end passed is closed by this read

    Args:
        rfq_id (str):
        round_ (Union[Unset, float]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SourcingAuctionBoard
    """

    return sync_detailed(
        rfq_id=rfq_id,
        client=client,
        round_=round_,
    ).parsed


async def asyncio_detailed(
    rfq_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    round_: Union[Unset, float] = UNSET,
) -> Response[SourcingAuctionBoard]:
    """[Buyer] The board of a round run as a reverse auction: the bidders by rank with their opening and
    standing totals, what the bidding took off the lowest opening total, when it ends (a late bid moves
    the end) and every bid in order. `?round=n` shows an earlier auction (default the latest). An
    auction whose end passed is closed by this read

    Args:
        rfq_id (str):
        round_ (Union[Unset, float]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[SourcingAuctionBoard]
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
    client: Union[AuthenticatedClient, Client],
    round_: Union[Unset, float] = UNSET,
) -> Optional[SourcingAuctionBoard]:
    """[Buyer] The board of a round run as a reverse auction: the bidders by rank with their opening and
    standing totals, what the bidding took off the lowest opening total, when it ends (a late bid moves
    the end) and every bid in order. `?round=n` shows an earlier auction (default the latest). An
    auction whose end passed is closed by this read

    Args:
        rfq_id (str):
        round_ (Union[Unset, float]):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        SourcingAuctionBoard
    """

    return (
        await asyncio_detailed(
            rfq_id=rfq_id,
            client=client,
            round_=round_,
        )
    ).parsed
