from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.feed_validation_result_findings_item_code import (
    FeedValidationResultFindingsItemCode,
    check_feed_validation_result_findings_item_code,
)
from ..types import UNSET, Unset

T = TypeVar("T", bound="FeedValidationResultFindingsItem")


@_attrs_define
class FeedValidationResultFindingsItem:
    """
    Attributes:
        contract_id (str | Unset):
        po_line_no (float | Unset):
        code (FeedValidationResultFindingsItemCode | Unset):
        message (str | Unset):
        invoice_line (float | Unset):
    """

    contract_id: str | Unset = UNSET
    po_line_no: float | Unset = UNSET
    code: FeedValidationResultFindingsItemCode | Unset = UNSET
    message: str | Unset = UNSET
    invoice_line: float | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        contract_id = self.contract_id

        po_line_no = self.po_line_no

        code: str | Unset = UNSET
        if not isinstance(self.code, Unset):
            code = self.code

        message = self.message

        invoice_line = self.invoice_line

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if po_line_no is not UNSET:
            field_dict["poLineNo"] = po_line_no
        if code is not UNSET:
            field_dict["code"] = code
        if message is not UNSET:
            field_dict["message"] = message
        if invoice_line is not UNSET:
            field_dict["invoiceLine"] = invoice_line

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        contract_id = d.pop("contractId", UNSET)

        po_line_no = d.pop("poLineNo", UNSET)

        _code = d.pop("code", UNSET)
        code: FeedValidationResultFindingsItemCode | Unset
        if isinstance(_code, Unset):
            code = UNSET
        else:
            code = check_feed_validation_result_findings_item_code(_code)

        message = d.pop("message", UNSET)

        invoice_line = d.pop("invoiceLine", UNSET)

        feed_validation_result_findings_item = cls(
            contract_id=contract_id,
            po_line_no=po_line_no,
            code=code,
            message=message,
            invoice_line=invoice_line,
        )

        feed_validation_result_findings_item.additional_properties = d
        return feed_validation_result_findings_item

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
