from http import HTTPStatus
from typing import Any, Dict, Optional, Union

import httpx

from ... import errors
from ...client import AuthenticatedClient, Client
from ...models.create_comment_input import CreateCommentInput
from ...models.document_comment_view import DocumentCommentView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    invoice_id: str,
    *,
    body: CreateCommentInput,
    buyer: Union[Unset, str] = UNSET,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Dict[str, Any]:
    headers: Dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    params: Dict[str, Any] = {}

    params["buyer"] = buyer

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: Dict[str, Any] = {
        "method": "post",
        "url": "/invoices/{invoice_id}/comments".format(
            invoice_id=invoice_id,
        ),
        "params": params,
    }

    _body = body.to_dict()

    _kwargs["json"] = _body
    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Optional[DocumentCommentView]:
    if response.status_code == 201:
        response_201 = DocumentCommentView.from_dict(response.json())

        return response_201
    if client.raise_on_unexpected_status:
        raise errors.UnexpectedStatus(response.status_code, response.content)
    else:
        return None


def _build_response(
    *, client: Union[AuthenticatedClient, Client], response: httpx.Response
) -> Response[DocumentCommentView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    invoice_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: CreateCommentInput,
    buyer: Union[Unset, str] = UNSET,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Response[DocumentCommentView]:
    """[Both] Comment on an invoice - internal to your team, or shared with the other side. A Supplier's
    comments are always shared. `mentions` notifies people in your own workspace. Human session only.

    Args:
        invoice_id (str):
        buyer (Union[Unset, str]):
        idempotency_key (Union[Unset, str]):
        body (CreateCommentInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DocumentCommentView]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        body=body,
        buyer=buyer,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    invoice_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: CreateCommentInput,
    buyer: Union[Unset, str] = UNSET,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Optional[DocumentCommentView]:
    """[Both] Comment on an invoice - internal to your team, or shared with the other side. A Supplier's
    comments are always shared. `mentions` notifies people in your own workspace. Human session only.

    Args:
        invoice_id (str):
        buyer (Union[Unset, str]):
        idempotency_key (Union[Unset, str]):
        body (CreateCommentInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DocumentCommentView
    """

    return sync_detailed(
        invoice_id=invoice_id,
        client=client,
        body=body,
        buyer=buyer,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    invoice_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: CreateCommentInput,
    buyer: Union[Unset, str] = UNSET,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Response[DocumentCommentView]:
    """[Both] Comment on an invoice - internal to your team, or shared with the other side. A Supplier's
    comments are always shared. `mentions` notifies people in your own workspace. Human session only.

    Args:
        invoice_id (str):
        buyer (Union[Unset, str]):
        idempotency_key (Union[Unset, str]):
        body (CreateCommentInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[DocumentCommentView]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        body=body,
        buyer=buyer,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    invoice_id: str,
    *,
    client: Union[AuthenticatedClient, Client],
    body: CreateCommentInput,
    buyer: Union[Unset, str] = UNSET,
    idempotency_key: Union[Unset, str] = UNSET,
) -> Optional[DocumentCommentView]:
    """[Both] Comment on an invoice - internal to your team, or shared with the other side. A Supplier's
    comments are always shared. `mentions` notifies people in your own workspace. Human session only.

    Args:
        invoice_id (str):
        buyer (Union[Unset, str]):
        idempotency_key (Union[Unset, str]):
        body (CreateCommentInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        DocumentCommentView
    """

    return (
        await asyncio_detailed(
            invoice_id=invoice_id,
            client=client,
            body=body,
            buyer=buyer,
            idempotency_key=idempotency_key,
        )
    ).parsed
