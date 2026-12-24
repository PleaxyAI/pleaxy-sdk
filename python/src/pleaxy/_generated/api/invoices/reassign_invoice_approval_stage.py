from http import HTTPStatus
from typing import Any
from urllib.parse import quote

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.invoice_buyer_view import InvoiceBuyerView
from ...models.reassign_approval_stage_input import ReassignApprovalStageInput
from ...types import Response


def _get_kwargs(
    invoice_id: str,
    *,
    body: ReassignApprovalStageInput,
) -> dict[str, Any]:
    headers: dict[str, Any] = {}

    _kwargs: dict[str, Any] = {
        "method": "post",
        "url": "/invoices/{invoice_id}/approval/reassign".format(
            invoice_id=quote(str(invoice_id), safe=""),
        ),
    }

    _kwargs["json"] = body.to_dict()

    headers["Content-Type"] = "application/json"

    _kwargs["headers"] = headers
    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | InvoiceBuyerView:
    if response.status_code == 201:
        response_201 = InvoiceBuyerView.from_dict(response.json())

        return response_201

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | InvoiceBuyerView]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReassignApprovalStageInput,
) -> Response[ApiError | InvoiceBuyerView]:
    """[Buyer, administrator] Reassign one pending approval step of this invoice to a different named
    employee. An approval step is actionable only by the employee it names, so this is the only way to
    move a step whose approver is gone or unassigned.

    Args:
        invoice_id (str):
        body (ReassignApprovalStageInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | InvoiceBuyerView]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        body=body,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    invoice_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReassignApprovalStageInput,
) -> ApiError | InvoiceBuyerView | None:
    """[Buyer, administrator] Reassign one pending approval step of this invoice to a different named
    employee. An approval step is actionable only by the employee it names, so this is the only way to
    move a step whose approver is gone or unassigned.

    Args:
        invoice_id (str):
        body (ReassignApprovalStageInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | InvoiceBuyerView
    """

    return sync_detailed(
        invoice_id=invoice_id,
        client=client,
        body=body,
    ).parsed


async def asyncio_detailed(
    invoice_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReassignApprovalStageInput,
) -> Response[ApiError | InvoiceBuyerView]:
    """[Buyer, administrator] Reassign one pending approval step of this invoice to a different named
    employee. An approval step is actionable only by the employee it names, so this is the only way to
    move a step whose approver is gone or unassigned.

    Args:
        invoice_id (str):
        body (ReassignApprovalStageInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | InvoiceBuyerView]
    """

    kwargs = _get_kwargs(
        invoice_id=invoice_id,
        body=body,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    invoice_id: str,
    *,
    client: AuthenticatedClient | Client,
    body: ReassignApprovalStageInput,
) -> ApiError | InvoiceBuyerView | None:
    """[Buyer, administrator] Reassign one pending approval step of this invoice to a different named
    employee. An approval step is actionable only by the employee it names, so this is the only way to
    move a step whose approver is gone or unassigned.

    Args:
        invoice_id (str):
        body (ReassignApprovalStageInput):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | InvoiceBuyerView
    """

    return (
        await asyncio_detailed(
            invoice_id=invoice_id,
            client=client,
            body=body,
        )
    ).parsed
