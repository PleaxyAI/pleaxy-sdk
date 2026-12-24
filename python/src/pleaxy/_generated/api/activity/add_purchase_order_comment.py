from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.create_comment_input import CreateCommentInput
from ...models.document_comment_view import DocumentCommentView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    po_id: str,
    *,
    body: CreateCommentInput,
    buyer: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    params: dict[str, Any] = {}

    params["buyer"] = buyer

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/purchase-orders/{po_id}/comments".format(
            po_id=quote(str(po_id), safe=""),
        ),
        "params": params,
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | DocumentCommentView:
    if response.status_code == 201:
        response_201 = DocumentCommentView.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | DocumentCommentView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateCommentInput,
    buyer: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[ApiError | DocumentCommentView]:
    """[Both] Comment on a purchase order - as AddInvoiceComment. Human session only.

    Args:
        po_id (str):
        buyer (str | Unset):
        idempotency_key (str | Unset):
        body (CreateCommentInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | DocumentCommentView]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        body=body,
        buyer=buyer,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateCommentInput,
    buyer: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> ApiError | DocumentCommentView | None:
    """[Both] Comment on a purchase order - as AddInvoiceComment. Human session only.

    Args:
        po_id (str):
        buyer (str | Unset):
        idempotency_key (str | Unset):
        body (CreateCommentInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | DocumentCommentView
    """

    return sync_detailed(
        po_id=po_id,
        client=client,
        body=body,
        buyer=buyer,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateCommentInput,
    buyer: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> Response[ApiError | DocumentCommentView]:
    """[Both] Comment on a purchase order - as AddInvoiceComment. Human session only.

    Args:
        po_id (str):
        buyer (str | Unset):
        idempotency_key (str | Unset):
        body (CreateCommentInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | DocumentCommentView]
    """

    kwargs = _get_kwargs(
        po_id=po_id,
        body=body,
        buyer=buyer,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    po_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: CreateCommentInput,
    buyer: str | Unset = UNSET,
    idempotency_key: str | Unset = UNSET,
) -> ApiError | DocumentCommentView | None:
    """[Both] Comment on a purchase order - as AddInvoiceComment. Human session only.

    Args:
        po_id (str):
        buyer (str | Unset):
        idempotency_key (str | Unset):
        body (CreateCommentInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | DocumentCommentView
    """

    return (
        await asyncio_detailed(
            po_id=po_id,
            client=client,
            body=body,
            buyer=buyer,
            idempotency_key=idempotency_key,
        )
    ).parsed
