from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.ai_attribution_response import AiAttributionResponse
from ...models.api_error import ApiError
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    period: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["period"] = period

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/ai-spend/attribution",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> AiAttributionResponse | ApiError:
    if response.status_code == 200:
        response_200 = AiAttributionResponse.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[AiAttributionResponse | ApiError]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    period: str | Unset = UNSET,
) -> Response[AiAttributionResponse | ApiError]:
    """[Buyer] The attribution rules that map a provider dimension (tag, label, project, workspace,
    api_key, inference_profile, resource_group, compartment, cluster) to a cost center, in order - first
    match wins - with what each matched in the period, what no rule matched and the dimension values
    behind it. 'view' on suppliers or on invoices.

    Args:
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiAttributionResponse | ApiError]
    """

    kwargs = _get_kwargs(
        period=period,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    period: str | Unset = UNSET,
) -> AiAttributionResponse | ApiError | None:
    """[Buyer] The attribution rules that map a provider dimension (tag, label, project, workspace,
    api_key, inference_profile, resource_group, compartment, cluster) to a cost center, in order - first
    match wins - with what each matched in the period, what no rule matched and the dimension values
    behind it. 'view' on suppliers or on invoices.

    Args:
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiAttributionResponse | ApiError
    """

    return sync_detailed(
        client=client,
        period=period,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    period: str | Unset = UNSET,
) -> Response[AiAttributionResponse | ApiError]:
    """[Buyer] The attribution rules that map a provider dimension (tag, label, project, workspace,
    api_key, inference_profile, resource_group, compartment, cluster) to a cost center, in order - first
    match wins - with what each matched in the period, what no rule matched and the dimension values
    behind it. 'view' on suppliers or on invoices.

    Args:
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[AiAttributionResponse | ApiError]
    """

    kwargs = _get_kwargs(
        period=period,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    period: str | Unset = UNSET,
) -> AiAttributionResponse | ApiError | None:
    """[Buyer] The attribution rules that map a provider dimension (tag, label, project, workspace,
    api_key, inference_profile, resource_group, compartment, cluster) to a cost center, in order - first
    match wins - with what each matched in the period, what no rule matched and the dimension values
    behind it. 'view' on suppliers or on invoices.

    Args:
        period (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        AiAttributionResponse | ApiError
    """

    return (
        await asyncio_detailed(
            client=client,
            period=period,
        )
    ).parsed
