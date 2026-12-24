from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.send_credit_request_result import SendCreditRequestResult
from ...types import Response


def _get_kwargs(
    credit_request_id: str,
) -> dict[str, Any]:

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/credit-requests/{credit_request_id}/send".format(
            credit_request_id=quote(str(credit_request_id), safe=""),
        ),
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | SendCreditRequestResult:
    if response.status_code == 200:
        response_200 = SendCreditRequestResult.from_dict(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | SendCreditRequestResult]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    credit_request_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | SendCreditRequestResult]:
    """[Buyer] Have Pleaxy send a draft: to the supplier's workspace on Pleaxy, to the contact email on its
    record, or both (filing on GetCreditRequest says which). The supplier sees each charge and answers;
    Pleaxy reminds it twice, then tells you. 400 when Pleaxy has no way to reach the supplier.

    Args:
        credit_request_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | SendCreditRequestResult]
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
    client: AuthenticatedClient | Client,
) -> ApiError | SendCreditRequestResult | None:
    """[Buyer] Have Pleaxy send a draft: to the supplier's workspace on Pleaxy, to the contact email on its
    record, or both (filing on GetCreditRequest says which). The supplier sees each charge and answers;
    Pleaxy reminds it twice, then tells you. 400 when Pleaxy has no way to reach the supplier.

    Args:
        credit_request_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | SendCreditRequestResult
    """

    return sync_detailed(
        credit_request_id=credit_request_id,
        client=client,
    ).parsed


async def asyncio_detailed(
    credit_request_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> Response[ApiError | SendCreditRequestResult]:
    """[Buyer] Have Pleaxy send a draft: to the supplier's workspace on Pleaxy, to the contact email on its
    record, or both (filing on GetCreditRequest says which). The supplier sees each charge and answers;
    Pleaxy reminds it twice, then tells you. 400 when Pleaxy has no way to reach the supplier.

    Args:
        credit_request_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | SendCreditRequestResult]
    """

    kwargs = _get_kwargs(
        credit_request_id=credit_request_id,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    credit_request_id: str,
    *,
    client: AuthenticatedClient | Client,
) -> ApiError | SendCreditRequestResult | None:
    """[Buyer] Have Pleaxy send a draft: to the supplier's workspace on Pleaxy, to the contact email on its
    record, or both (filing on GetCreditRequest says which). The supplier sees each charge and answers;
    Pleaxy reminds it twice, then tells you. 400 when Pleaxy has no way to reach the supplier.

    Args:
        credit_request_id (str):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | SendCreditRequestResult
    """

    return (
        await asyncio_detailed(
            credit_request_id=credit_request_id,
            client=client,
        )
    ).parsed
