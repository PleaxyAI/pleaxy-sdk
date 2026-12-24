from http import HTTPStatus
from typing import Any

import httpx

from ...client import AuthenticatedClient, Client
from ...models.api_error import ApiError
from ...models.employee_summary import EmployeeSummary
from ...models.list_employees_role import ListEmployeesRole
from ...types import UNSET, Response


def _get_kwargs(
    *,
    role: ListEmployeesRole,
) -> dict[str, Any]:

    params: dict[str, Any] = {}

    json_role: str = role
    params["role"] = json_role

    params = {k: v for k, v in params.items() if v is not UNSET and v is not None}

    _kwargs: dict[str, Any] = {
        "method": "get",
        "url": "/employees",
        "params": params,
    }

    return _kwargs


def _parse_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> ApiError | list[EmployeeSummary]:
    if response.status_code == 200:
        response_200 = []
        _response_200 = response.json()
        for response_200_item_data in _response_200:
            response_200_item = EmployeeSummary.from_dict(response_200_item_data)

            response_200.append(response_200_item)

        return response_200

    response_default = ApiError.from_dict(response.json())

    return response_default


def _build_response(
    *, client: AuthenticatedClient | Client, response: httpx.Response
) -> Response[ApiError | list[EmployeeSummary]]:
    return Response(
        status_code=HTTPStatus(response.status_code),
        content=response.content,
        headers=response.headers,
        parsed=_parse_response(client=client, response=response),
    )


def sync_detailed(
    *,
    client: AuthenticatedClient | Client,
    role: ListEmployeesRole,
) -> Response[ApiError | list[EmployeeSummary]]:
    """[Both] List employees in this workspace - e.g. for the approval-chain approver picker

    Args:
        role (ListEmployeesRole):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | list[EmployeeSummary]]
    """

    kwargs = _get_kwargs(
        role=role,
    )

    response = client.get_httpx_client().request(
        **kwargs,
    )

    return _build_response(client=client, response=response)


def sync(
    *,
    client: AuthenticatedClient | Client,
    role: ListEmployeesRole,
) -> ApiError | list[EmployeeSummary] | None:
    """[Both] List employees in this workspace - e.g. for the approval-chain approver picker

    Args:
        role (ListEmployeesRole):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | list[EmployeeSummary]
    """

    return sync_detailed(
        client=client,
        role=role,
    ).parsed


async def asyncio_detailed(
    *,
    client: AuthenticatedClient | Client,
    role: ListEmployeesRole,
) -> Response[ApiError | list[EmployeeSummary]]:
    """[Both] List employees in this workspace - e.g. for the approval-chain approver picker

    Args:
        role (ListEmployeesRole):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        Response[ApiError | list[EmployeeSummary]]
    """

    kwargs = _get_kwargs(
        role=role,
    )

    response = await client.get_async_httpx_client().request(**kwargs)

    return _build_response(client=client, response=response)


async def asyncio(
    *,
    client: AuthenticatedClient | Client,
    role: ListEmployeesRole,
) -> ApiError | list[EmployeeSummary] | None:
    """[Both] List employees in this workspace - e.g. for the approval-chain approver picker

    Args:
        role (ListEmployeesRole):

    Raises:
        errors.UnexpectedStatus: If the server returns an undocumented status code and Client.raise_on_unexpected_status is True.
        httpx.TimeoutException: If the request takes longer than Client.timeout.

    Returns:
        ApiError | list[EmployeeSummary]
    """

    return (
        await asyncio_detailed(
            client=client,
            role=role,
        )
    ).parsed
