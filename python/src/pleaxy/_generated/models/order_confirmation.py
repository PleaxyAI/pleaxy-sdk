from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.order_confirmation_operation import (
    OrderConfirmationOperation,
    check_order_confirmation_operation,
)
from ..models.order_confirmation_outcome import (
    OrderConfirmationOutcome,
    check_order_confirmation_outcome,
)
from ..models.order_confirmation_source import (
    OrderConfirmationSource,
    check_order_confirmation_source,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.order_confirmation_decision import OrderConfirmationDecision
    from ..models.order_confirmation_line import OrderConfirmationLine


T = TypeVar("T", bound="OrderConfirmation")


@_attrs_define
class OrderConfirmation:
    """
    Attributes:
        id (str):
        po_id (str | Unset):
        outcome (OrderConfirmationOutcome | Unset):
        confirm_id (str | Unset):
        operation (OrderConfirmationOperation | Unset):
        delivery_date (str | Unset):
        note (str | Unset):
        lines (list[OrderConfirmationLine] | Unset):
        source (OrderConfirmationSource | Unset):
        created_at (str | Unset):
        decision (OrderConfirmationDecision | Unset):
    """

    id: str
    po_id: str | Unset = UNSET
    outcome: OrderConfirmationOutcome | Unset = UNSET
    confirm_id: str | Unset = UNSET
    operation: OrderConfirmationOperation | Unset = UNSET
    delivery_date: str | Unset = UNSET
    note: str | Unset = UNSET
    lines: list[OrderConfirmationLine] | Unset = UNSET
    source: OrderConfirmationSource | Unset = UNSET
    created_at: str | Unset = UNSET
    decision: OrderConfirmationDecision | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        po_id = self.po_id

        outcome: str | Unset = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome

        confirm_id = self.confirm_id

        operation: str | Unset = UNSET
        if not isinstance(self.operation, Unset):
            operation = self.operation

        delivery_date = self.delivery_date

        note = self.note

        lines: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.lines, Unset):
            lines = []
            for lines_item_data in self.lines:
                lines_item = lines_item_data.to_dict()
                lines.append(lines_item)

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        created_at = self.created_at

        decision: dict[str, Any] | Unset = UNSET
        if not isinstance(self.decision, Unset):
            decision = self.decision.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if po_id is not UNSET:
            field_dict["poId"] = po_id
        if outcome is not UNSET:
            field_dict["outcome"] = outcome
        if confirm_id is not UNSET:
            field_dict["confirmId"] = confirm_id
        if operation is not UNSET:
            field_dict["operation"] = operation
        if delivery_date is not UNSET:
            field_dict["deliveryDate"] = delivery_date
        if note is not UNSET:
            field_dict["note"] = note
        if lines is not UNSET:
            field_dict["lines"] = lines
        if source is not UNSET:
            field_dict["source"] = source
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if decision is not UNSET:
            field_dict["decision"] = decision

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.order_confirmation_decision import OrderConfirmationDecision
        from ..models.order_confirmation_line import OrderConfirmationLine

        d = dict(src_dict)
        id = d.pop("id")

        po_id = d.pop("poId", UNSET)

        _outcome = d.pop("outcome", UNSET)
        outcome: OrderConfirmationOutcome | Unset
        if isinstance(_outcome, Unset):
            outcome = UNSET
        else:
            outcome = check_order_confirmation_outcome(_outcome)

        confirm_id = d.pop("confirmId", UNSET)

        _operation = d.pop("operation", UNSET)
        operation: OrderConfirmationOperation | Unset
        if isinstance(_operation, Unset):
            operation = UNSET
        else:
            operation = check_order_confirmation_operation(_operation)

        delivery_date = d.pop("deliveryDate", UNSET)

        note = d.pop("note", UNSET)

        _lines = d.pop("lines", UNSET)
        lines: list[OrderConfirmationLine] | Unset = UNSET
        if _lines is not UNSET:
            lines = []
            for lines_item_data in _lines:
                lines_item = OrderConfirmationLine.from_dict(lines_item_data)

                lines.append(lines_item)

        _source = d.pop("source", UNSET)
        source: OrderConfirmationSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_order_confirmation_source(_source)

        created_at = d.pop("createdAt", UNSET)

        _decision = d.pop("decision", UNSET)
        decision: OrderConfirmationDecision | Unset
        if isinstance(_decision, Unset):
            decision = UNSET
        else:
            decision = OrderConfirmationDecision.from_dict(_decision)

        order_confirmation = cls(
            id=id,
            po_id=po_id,
            outcome=outcome,
            confirm_id=confirm_id,
            operation=operation,
            delivery_date=delivery_date,
            note=note,
            lines=lines,
            source=source,
            created_at=created_at,
            decision=decision,
        )

        order_confirmation.additional_properties = d
        return order_confirmation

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
