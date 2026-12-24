from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.buyer_credit_note_view import BuyerCreditNoteView
from ...models.create_credit_note_input import CreateCreditNoteInput
from ...models.supplier_credit_note_view import SupplierCreditNoteView
from ...types import UNSET, Response, Unset


def _get_kwargs(
    *,
    body: CreateCreditNoteInput,
    idempotency_key: str | Unset = UNSET,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}
    if not isinstance(idempotency_key, Unset):
        headers["Idempotency-Key"] = idempotency_key

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/credit-notes",
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | BuyerCreditNoteView | SupplierCreditNoteView:
    if response.status_code == 201:

        def _parse_response_201(
            data: object,
        ) -> BuyerCreditNoteView | SupplierCreditNoteView:
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                componentsschemas_create_credit_note_result_type_0 = (
                    SupplierCreditNoteView.from_dict(data)
                )

                return componentsschemas_create_credit_note_result_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            componentsschemas_create_credit_note_result_type_1 = (
                BuyerCreditNoteView.from_dict(data)
            )

            return componentsschemas_create_credit_note_result_type_1

        response_201 = _parse_response_201(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | BuyerCreditNoteView | SupplierCreditNoteView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateCreditNoteInput,
    idempotency_key: str | Unset = UNSET,
) -> Response[ApiError | BuyerCreditNoteView | SupplierCreditNoteView]:
    """[Both] Issue a credit note against the invoice it corrects (invoiceId) or a counterparty
    (connectionId); a buyer records one it received the same way, optionally from a document Pleaxy read
    (sourceImportId). Its total is computed from its lines and tax. One that corrects an invoice and
    isn't for more than it is accepted at once; otherwise the buyer accepts or rejects it.

    Args:
        idempotency_key (str | Unset):
        body (CreateCreditNoteInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | BuyerCreditNoteView | SupplierCreditNoteView]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    body: CreateCreditNoteInput,
    idempotency_key: str | Unset = UNSET,
) -> ApiError | BuyerCreditNoteView | SupplierCreditNoteView | None:
    """[Both] Issue a credit note against the invoice it corrects (invoiceId) or a counterparty
    (connectionId); a buyer records one it received the same way, optionally from a document Pleaxy read
    (sourceImportId). Its total is computed from its lines and tax. One that corrects an invoice and
    isn't for more than it is accepted at once; otherwise the buyer accepts or rejects it.

    Args:
        idempotency_key (str | Unset):
        body (CreateCreditNoteInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | BuyerCreditNoteView | SupplierCreditNoteView
    """

    return sync_detailed(
        client=client,
        body=body,
        idempotency_key=idempotency_key,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    body: CreateCreditNoteInput,
    idempotency_key: str | Unset = UNSET,
) -> Response[ApiError | BuyerCreditNoteView | SupplierCreditNoteView]:
    """[Both] Issue a credit note against the invoice it corrects (invoiceId) or a counterparty
    (connectionId); a buyer records one it received the same way, optionally from a document Pleaxy read
    (sourceImportId). Its total is computed from its lines and tax. One that corrects an invoice and
    isn't for more than it is accepted at once; otherwise the buyer accepts or rejects it.

    Args:
        idempotency_key (str | Unset):
        body (CreateCreditNoteInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | BuyerCreditNoteView | SupplierCreditNoteView]
    """

    kwargs = _get_kwargs(
        body=body,
        idempotency_key=idempotency_key,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    body: CreateCreditNoteInput,
    idempotency_key: str | Unset = UNSET,
) -> ApiError | BuyerCreditNoteView | SupplierCreditNoteView | None:
    """[Both] Issue a credit note against the invoice it corrects (invoiceId) or a counterparty
    (connectionId); a buyer records one it received the same way, optionally from a document Pleaxy read
    (sourceImportId). Its total is computed from its lines and tax. One that corrects an invoice and
    isn't for more than it is accepted at once; otherwise the buyer accepts or rejects it.

    Args:
        idempotency_key (str | Unset):
        body (CreateCreditNoteInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | BuyerCreditNoteView | SupplierCreditNoteView
    """

    return (
        await asyncio_detailed(
            client=client,
            body=body,
            idempotency_key=idempotency_key,
        )
    ).parsed
