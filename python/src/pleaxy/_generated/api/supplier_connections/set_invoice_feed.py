from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.set_invoice_feed_input import SetInvoiceFeedInput
from ...models.set_invoice_feed_result_type_0 import SetInvoiceFeedResultType0
from ...models.set_invoice_feed_result_type_1 import SetInvoiceFeedResultType1
from ...types import Response


def _get_kwargs(
    connection_id: str,
    *,
    body: SetInvoiceFeedInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "put",
        "url": "/supplier-connections/{connection_id}/invoice-feed".format(
            connection_id=quote(str(connection_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | SetInvoiceFeedResultType0 | SetInvoiceFeedResultType1:
    if response.status_code == 200:

        def _parse_response_200(
            data: object,
        ) -> SetInvoiceFeedResultType0 | SetInvoiceFeedResultType1:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_set_invoice_feed_result_type_0 = (
                    SetInvoiceFeedResultType0.from_dict(data)
                )

                return componentsschemas_set_invoice_feed_result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_set_invoice_feed_result_type_1 = (
                SetInvoiceFeedResultType1.from_dict(data)
            )

            return componentsschemas_set_invoice_feed_result_type_1

        response_200 = _parse_response_200(response.json())

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | SetInvoiceFeedResultType0 | SetInvoiceFeedResultType1]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetInvoiceFeedInput,
) -> Response[ApiError | SetInvoiceFeedResultType0 | SetInvoiceFeedResultType1]:
    """[Buyer] Turn this supplier's automated invoices on or off - whether it may send invoices to you with
    an invoices:feed API key (POST .../invoices/connections/:connectionId). On from the moment you
    approve the supplier; turning it off refuses the very next one, and invoices already received stay.
    Approved connections only (400 COUNTERPARTY_NOT_ACTIVE). Human session only.

    Args:
        connection_id (str):
        body (SetInvoiceFeedInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | SetInvoiceFeedResultType0 | SetInvoiceFeedResultType1]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetInvoiceFeedInput,
) -> ApiError | SetInvoiceFeedResultType0 | SetInvoiceFeedResultType1 | None:
    """[Buyer] Turn this supplier's automated invoices on or off - whether it may send invoices to you with
    an invoices:feed API key (POST .../invoices/connections/:connectionId). On from the moment you
    approve the supplier; turning it off refuses the very next one, and invoices already received stay.
    Approved connections only (400 COUNTERPARTY_NOT_ACTIVE). Human session only.

    Args:
        connection_id (str):
        body (SetInvoiceFeedInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | SetInvoiceFeedResultType0 | SetInvoiceFeedResultType1
    """

    return sync_detailed(
        connection_id=connection_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetInvoiceFeedInput,
) -> Response[ApiError | SetInvoiceFeedResultType0 | SetInvoiceFeedResultType1]:
    """[Buyer] Turn this supplier's automated invoices on or off - whether it may send invoices to you with
    an invoices:feed API key (POST .../invoices/connections/:connectionId). On from the moment you
    approve the supplier; turning it off refuses the very next one, and invoices already received stay.
    Approved connections only (400 COUNTERPARTY_NOT_ACTIVE). Human session only.

    Args:
        connection_id (str):
        body (SetInvoiceFeedInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | SetInvoiceFeedResultType0 | SetInvoiceFeedResultType1]
    """

    kwargs = _get_kwargs(
        connection_id=connection_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    connection_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: SetInvoiceFeedInput,
) -> ApiError | SetInvoiceFeedResultType0 | SetInvoiceFeedResultType1 | None:
    """[Buyer] Turn this supplier's automated invoices on or off - whether it may send invoices to you with
    an invoices:feed API key (POST .../invoices/connections/:connectionId). On from the moment you
    approve the supplier; turning it off refuses the very next one, and invoices already received stay.
    Approved connections only (400 COUNTERPARTY_NOT_ACTIVE). Human session only.

    Args:
        connection_id (str):
        body (SetInvoiceFeedInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | SetInvoiceFeedResultType0 | SetInvoiceFeedResultType1
    """

    return (
        await asyncio_detailed(
            connection_id=connection_id,
            client=client,
            body=body,
        )
    ).parsed
