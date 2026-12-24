from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.sourcing_comparison import SourcingComparison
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
        "url": "/sourcing-events/{rfq_id}/comparison".format(
            rfq_id=quote(str(rfq_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | SourcingComparison:
    if response.status_code == 200:
        response_200 = SourcingComparison.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | SourcingComparison]:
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
) -> Response[ApiError | SourcingComparison]:
    """[Buyer] The answers side by side: per line each price and total (lowest marked), totals, lead times
    against needed-by, terms, risk and onboarding; with criteria the weighted total, with evaluators
    their averages and spread (hidden from an evaluator until its own scorecard is in). `?round=n` shows
    an earlier round (default the latest). Refused while the current round is sealed

    Args:
        rfq_id (str):
        round_ (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | SourcingComparison]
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
) -> ApiError | SourcingComparison | None:
    """[Buyer] The answers side by side: per line each price and total (lowest marked), totals, lead times
    against needed-by, terms, risk and onboarding; with criteria the weighted total, with evaluators
    their averages and spread (hidden from an evaluator until its own scorecard is in). `?round=n` shows
    an earlier round (default the latest). Refused while the current round is sealed

    Args:
        rfq_id (str):
        round_ (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | SourcingComparison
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
) -> Response[ApiError | SourcingComparison]:
    """[Buyer] The answers side by side: per line each price and total (lowest marked), totals, lead times
    against needed-by, terms, risk and onboarding; with criteria the weighted total, with evaluators
    their averages and spread (hidden from an evaluator until its own scorecard is in). `?round=n` shows
    an earlier round (default the latest). Refused while the current round is sealed

    Args:
        rfq_id (str):
        round_ (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | SourcingComparison]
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
) -> ApiError | SourcingComparison | None:
    """[Buyer] The answers side by side: per line each price and total (lowest marked), totals, lead times
    against needed-by, terms, risk and onboarding; with criteria the weighted total, with evaluators
    their averages and spread (hidden from an evaluator until its own scorecard is in). `?round=n` shows
    an earlier round (default the latest). Refused while the current round is sealed

    Args:
        rfq_id (str):
        round_ (float | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | SourcingComparison
    """

    return (
        await asyncio_detailed(
            rfq_id=rfq_id,
            client=client,
            round_=round_,
        )
    ).parsed
