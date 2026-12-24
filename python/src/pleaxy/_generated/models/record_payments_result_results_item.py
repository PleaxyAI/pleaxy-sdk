from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.record_payments_result_results_item_outcome import (
    RecordPaymentsResultResultsItemOutcome,
    check_record_payments_result_results_item_outcome,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.error_params import ErrorParams


T = TypeVar("T", bound="RecordPaymentsResultResultsItem")


@_attrs_define
class RecordPaymentsResultResultsItem:
    """
    Attributes:
        status (float | Unset):
        code (str | Unset):
        message (str | Unset):
        message_id (str | Unset):
        params (ErrorParams | Unset):
        invoice_id (str | Unset):
        outcome (RecordPaymentsResultResultsItemOutcome | Unset):
    """

    status: float | Unset = UNSET
    code: str | Unset = UNSET
    message: str | Unset = UNSET
    message_id: str | Unset = UNSET
    params: ErrorParams | Unset = UNSET
    invoice_id: str | Unset = UNSET
    outcome: RecordPaymentsResultResultsItemOutcome | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        status = self.status

        code = self.code

        message = self.message

        message_id = self.message_id

        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        invoice_id = self.invoice_id

        outcome: str | Unset = UNSET
        if not isinstance(self.outcome, Unset):
            outcome = self.outcome

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if status is not UNSET:
            field_dict["status"] = status
        if code is not UNSET:
            field_dict["code"] = code
        if message is not UNSET:
            field_dict["message"] = message
        if message_id is not UNSET:
            field_dict["messageId"] = message_id
        if params is not UNSET:
            field_dict["params"] = params
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if outcome is not UNSET:
            field_dict["outcome"] = outcome

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.error_params import ErrorParams

        d = dict(src_dict)
        status = d.pop("status", UNSET)

        code = d.pop("code", UNSET)

        message = d.pop("message", UNSET)

        message_id = d.pop("messageId", UNSET)

        _params = d.pop("params", UNSET)
        params: ErrorParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = ErrorParams.from_dict(_params)

        invoice_id = d.pop("invoiceId", UNSET)

        _outcome = d.pop("outcome", UNSET)
        outcome: RecordPaymentsResultResultsItemOutcome | Unset
        if isinstance(_outcome, Unset):
            outcome = UNSET
        else:
            outcome = check_record_payments_result_results_item_outcome(_outcome)

        record_payments_result_results_item = cls(
            status=status,
            code=code,
            message=message,
            message_id=message_id,
            params=params,
            invoice_id=invoice_id,
            outcome=outcome,
        )

        record_payments_result_results_item.additional_properties = d
        return record_payments_result_results_item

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
