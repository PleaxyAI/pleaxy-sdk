from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.document_comment_view import DocumentCommentView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    invoice_id: str,
    comment_id: str,
    *,
    buyer: str | Unset = UNSET,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    params["buyer"] = buyer

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "delete",
        "url": "/invoices/{invoice_id}/comments/{comment_id}".format(
            invoice_id=quote(str(invoice_id), safe=""),
            comment_id=quote(str(comment_id), safe=""),
        ),
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | DocumentCommentView:
    if response.status_code == 200:
        response_200 = DocumentCommentView.from_dict(response.json())

        return response_200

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
    invoice_id: str,
    comment_id: str,
    *,
    client: AuthenticatedClient | Client,
    buyer: str | Unset = UNSET,
) -> Response[ApiError | DocumentCommentView]:
    """[Both] Take back your own comment on an invoice: its text is removed, the thread keeps that a
    comment was made. Human session only.

    Args:
        invoice_id (str):
        comment_id (str):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | DocumentCommentView]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        comment_id=comment_id,
        buyer=buyer,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    invoice_id: str,
    comment_id: str,
    *,
    client: AuthenticatedClient | Client,
    buyer: str | Unset = UNSET,
) -> ApiError | DocumentCommentView | None:
    """[Both] Take back your own comment on an invoice: its text is removed, the thread keeps that a
    comment was made. Human session only.

    Args:
        invoice_id (str):
        comment_id (str):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | DocumentCommentView
    """

    return sync_detailed(
        invoice_id=invoice_id,
        comment_id=comment_id,
        client=client,
        buyer=buyer,
    ).parsed


async def asyncio_detailed(
    invoice_id: str,
    comment_id: str,
    *,
    client: AuthenticatedClient | Client,
    buyer: str | Unset = UNSET,
) -> Response[ApiError | DocumentCommentView]:
    """[Both] Take back your own comment on an invoice: its text is removed, the thread keeps that a
    comment was made. Human session only.

    Args:
        invoice_id (str):
        comment_id (str):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | DocumentCommentView]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        comment_id=comment_id,
        buyer=buyer,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    invoice_id: str,
    comment_id: str,
    *,
    client: AuthenticatedClient | Client,
    buyer: str | Unset = UNSET,
) -> ApiError | DocumentCommentView | None:
    """[Both] Take back your own comment on an invoice: its text is removed, the thread keeps that a
    comment was made. Human session only.

    Args:
        invoice_id (str):
        comment_id (str):
        buyer (str | Unset):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | DocumentCommentView
    """

    return (
        await asyncio_detailed(
            invoice_id=invoice_id,
            comment_id=comment_id,
            client=client,
            buyer=buyer,
        )
    ).parsed
