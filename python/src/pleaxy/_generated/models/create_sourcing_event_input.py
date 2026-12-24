from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.sourcing_line_input import SourcingLineInput


T = TypeVar("T", bound="CreateSourcingEventInput")


@_attrs_define
class CreateSourcingEventInput:
    """
    Attributes:
        from_request_id (str | Unset): An approved purchase request with no order: its lines, cost center, GL account,
            needed-by and files are copied, and it moves to `sourcing`.
        title (str | Unset): 1–200 characters. From a request: the request's title unless given.
        description (str | Unset): What the suppliers are asked for, up to 5,000 characters.
        currency (str | Unset): ISO 4217: the currency suppliers answer in. Default: the request's, else the
            workspace's.
        due_at (str | Unset): The answer deadline, an ISO timestamp; it must be in the future when the RFQ is sent.
            Default: 7 days from now.
        sealed (bool | Unset): Sealed (the default): until it closes, the buyer sees who answered and when, never prices
            or files.
        lines (list[SourcingLineInput] | Unset): From a request: the request's lines unless given.
        cost_center (str | Unset):
        gl_code (str | Unset):
    """

    from_request_id: str | Unset = UNSET
    title: str | Unset = UNSET
    description: str | Unset = UNSET
    currency: str | Unset = UNSET
    due_at: str | Unset = UNSET
    sealed: bool | Unset = UNSET
    lines: list[SourcingLineInput] | Unset = UNSET
    cost_center: str | Unset = UNSET
    gl_code: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from_request_id = self.from_request_id

        title = self.title

        description = self.description

        currency = self.currency

        due_at = self.due_at

        sealed = self.sealed

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        cost_center = self.cost_center

        gl_code = self.gl_code

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if from_request_id is not UNSET:
            field_dict["fromRequestId"] = from_request_id
        if title is not UNSET:
            field_dict["title"] = title
        if description is not UNSET:
            field_dict["description"] = description
        if currency is not UNSET:
            field_dict["currency"] = currency
        if due_at is not UNSET:
            field_dict["dueAt"] = due_at
        if sealed is not UNSET:
            field_dict["sealed"] = sealed
        if lines is not UNSET:
            field_dict["lines"] = lines
        if cost_center is not UNSET:
            field_dict["costCenter"] = cost_center
        if gl_code is not UNSET:
            field_dict["glCode"] = gl_code

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.sourcing_line_input import SourcingLineInput

        d = dict(src_dict)
        from_request_id = d.pop("fromRequestId", UNSET)

        title = d.pop("title", UNSET)

        description = d.pop("description", UNSET)

        currency = d.pop("currency", UNSET)

        due_at = d.pop("dueAt", UNSET)

        sealed = d.pop("sealed", UNSET)

        _lines = d.pop("lines", UNSET)
        lines: list[SourcingLineInput] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = SourcingLineInput.from_dict(lines_item_data)

                lines.append(lines_item)

        cost_center = d.pop("costCenter", UNSET)

        gl_code = d.pop("glCode", UNSET)

        create_sourcing_event_input = cls(
            from_request_id=from_request_id,
            title=title,
            description=description,
            currency=currency,
            due_at=due_at,
            sealed=sealed,
            lines=lines,
            cost_center=cost_center,
            gl_code=gl_code,
        )

        create_sourcing_event_input.additional_properties = d
        return create_sourcing_event_input

    @property
    def additional_keys(self) -> list[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
