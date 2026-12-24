from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.create_focus_source_input import CreateFocusSourceInput
from ...models.focus_source_view import FocusSourceView
from ...types import Response


def _get_kwargs(
    *,
    body: CreateFocusSourceInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/focus-sources",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | FocusSourceView:
    if response.status_code == 201:
        response_201 = FocusSourceView.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | FocusSourceView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateFocusSourceInput,
) -> Response[ApiError | FocusSourceView]:
    """[Buyer] Add a FOCUS source: kind aws_s3 (with connectionId of an AWS connection and aws: bucket,
    prefix, region), azure_blob, gcp_bigquery, oci or s3_compatible. A cloud's source becomes its
    connection's AI lines source, replacing the connector's own AI read. Pleaxy reads it daily, and now
    with SyncFocusSource. 'edit' on invoices; a signed-in person only.

    Args:
        body (CreateFocusSourceInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | FocusSourceView]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateFocusSourceInput,
) -> ApiError | FocusSourceView | None:
    """[Buyer] Add a FOCUS source: kind aws_s3 (with connectionId of an AWS connection and aws: bucket,
    prefix, region), azure_blob, gcp_bigquery, oci or s3_compatible. A cloud's source becomes its
    connection's AI lines source, replacing the connector's own AI read. Pleaxy reads it daily, and now
    with SyncFocusSource. 'edit' on invoices; a signed-in person only.

    Args:
        body (CreateFocusSourceInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | FocusSourceView
    """

    return sync_detailed(
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateFocusSourceInput,
) -> Response[ApiError | FocusSourceView]:
    """[Buyer] Add a FOCUS source: kind aws_s3 (with connectionId of an AWS connection and aws: bucket,
    prefix, region), azure_blob, gcp_bigquery, oci or s3_compatible. A cloud's source becomes its
    connection's AI lines source, replacing the connector's own AI read. Pleaxy reads it daily, and now
    with SyncFocusSource. 'edit' on invoices; a signed-in person only.

    Args:
        body (CreateFocusSourceInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | FocusSourceView]
    """

    kwargs = _get_kwargs(
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateFocusSourceInput,
) -> ApiError | FocusSourceView | None:
    """[Buyer] Add a FOCUS source: kind aws_s3 (with connectionId of an AWS connection and aws: bucket,
    prefix, region), azure_blob, gcp_bigquery, oci or s3_compatible. A cloud's source becomes its
    connection's AI lines source, replacing the connector's own AI read. Pleaxy reads it daily, and now
    with SyncFocusSource. 'edit' on invoices; a signed-in person only.

    Args:
        body (CreateFocusSourceInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | FocusSourceView
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
        )
    ).parsed
