from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invoice_control_finding_code import (
    InvoiceControlFindingCode,
    check_invoice_control_finding_code,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.server_message_params import ServerMessageParams


T = TypeVar("T", bound="InvoiceControlFinding")


@_attrs_define
class InvoiceControlFinding:
    """
    Attributes:
        code (InvoiceControlFindingCode | Unset):
        message (str | Unset):
        message_id (str | Unset):
        params (ServerMessageParams | Unset):
        invoice_line (float | Unset):
        po_line_no (float | Unset):
        contract_id (str | Unset):
        allowed (float | Unset):
        billed (float | Unset):
        contract_version (float | Unset):
    """

    code: InvoiceControlFindingCode | Unset = UNSET
    message: str | Unset = UNSET
    message_id: str | Unset = UNSET
    params: ServerMessageParams | Unset = UNSET
    invoice_line: float | Unset = UNSET
    po_line_no: float | Unset = UNSET
    contract_id: str | Unset = UNSET
    allowed: float | Unset = UNSET
    billed: float | Unset = UNSET
    contract_version: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        code: str | Unset = UNSET
        if not isinstance(self.code, Unset):
            code = self.code

        message = self.message

        message_id = self.message_id

        params: dict[str, Any] | Unset = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        invoice_line = self.invoice_line

        po_line_no = self.po_line_no

        contract_id = self.contract_id

        allowed = self.allowed

        billed = self.billed

        contract_version = self.contract_version

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if code is not UNSET:
            field_dict["code"] = code
        if message is not UNSET:
            field_dict["message"] = message
        if message_id is not UNSET:
            field_dict["messageId"] = message_id
        if params is not UNSET:
            field_dict["params"] = params
        if invoice_line is not UNSET:
            field_dict["invoiceLine"] = invoice_line
        if po_line_no is not UNSET:
            field_dict["poLineNo"] = po_line_no
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if allowed is not UNSET:
            field_dict["allowed"] = allowed
        if billed is not UNSET:
            field_dict["billed"] = billed
        if contract_version is not UNSET:
            field_dict["contractVersion"] = contract_version

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.server_message_params import ServerMessageParams

        d = dict(src_dict)
        _code = d.pop("code", UNSET)
        code: InvoiceControlFindingCode | Unset
        if isinstance(_code, Unset):
            code = UNSET
        else:
            code = check_invoice_control_finding_code(_code)

        message = d.pop("message", UNSET)

        message_id = d.pop("messageId", UNSET)

        _params = d.pop("params", UNSET)
        params: ServerMessageParams | Unset
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = ServerMessageParams.from_dict(_params)

        invoice_line = d.pop("invoiceLine", UNSET)

        po_line_no = d.pop("poLineNo", UNSET)

        contract_id = d.pop("contractId", UNSET)

        allowed = d.pop("allowed", UNSET)

        billed = d.pop("billed", UNSET)

        contract_version = d.pop("contractVersion", UNSET)

        invoice_control_finding = cls(
            code=code,
            message=message,
            message_id=message_id,
            params=params,
            invoice_line=invoice_line,
            po_line_no=po_line_no,
            contract_id=contract_id,
            allowed=allowed,
            billed=billed,
            contract_version=contract_version,
        )

        invoice_control_finding.additional_properties = d
        return invoice_control_finding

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
