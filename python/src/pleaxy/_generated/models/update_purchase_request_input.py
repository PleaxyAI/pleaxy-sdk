from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.purchase_request_answer_input import PurchaseRequestAnswerInput
    from ..models.purchase_request_line_input import PurchaseRequestLineInput
    from ..models.purchase_request_supplier_input import PurchaseRequestSupplierInput


T = TypeVar("T", bound="UpdatePurchaseRequestInput")


@_attrs_define
class UpdatePurchaseRequestInput:
    """
    Attributes:
        title (str | Unset): What is needed, in a few words.
        description (str | Unset): Why it is needed: the business reason. Required to submit.
        cost_center (str | Unset): The cost center (a code or name on the workspace's list, stored as its code).
            Required to submit when the workspace keeps a list.
        gl_code (str | Unset): The GL account (spend category), when it isn't the cost center's.
        supplier (PurchaseRequestSupplierInput | Unset):
        line_items (list[PurchaseRequestLineInput] | Unset): What is needed, line by line (one line is fine for an
            estimate).
        currency (str | Unset): ISO 4217; the workspace's currency when absent.
        needed_by (str | Unset): When it's needed, YYYY-MM-DD.
        quote_import_id (str | Unset): A quote uploaded through the quote import, to attach.
        notes (str | Unset): Anything procurement should know.
        request_type_id (str | Unset): The request type (GET /request-types). Required when the workspace has an active
            type. The type's GL account and line type fill in what the request leaves out.
        answers (list[PurchaseRequestAnswerInput] | Unset): Answers to the type's questions, by fieldId. On an update,
            the whole set (omit to keep them). A draft may leave questions blank; submitting needs every required question
            the answers make visible.
    """

    title: str | Unset = UNSET
    description: str | Unset = UNSET
    cost_center: str | Unset = UNSET
    gl_code: str | Unset = UNSET
    supplier: PurchaseRequestSupplierInput | Unset = UNSET
    line_items: list[PurchaseRequestLineInput] | Unset = UNSET
    currency: str | Unset = UNSET
    needed_by: str | Unset = UNSET
    quote_import_id: str | Unset = UNSET
    notes: str | Unset = UNSET
    request_type_id: str | Unset = UNSET
    answers: list[PurchaseRequestAnswerInput] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        title = self.title

        description = self.description

        cost_center = self.cost_center

        gl_code = self.gl_code

        supplier: dict[str, Any] | Unset = UNSET
        if not isinstance(self.supplier, Unset):
            supplier = self.supplier.to_dict()

        line_items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.line_items, Unset):
            line_items = []
            for line_items_item_data in self.line_items:
                line_items_item = line_items_item_data.to_dict()
                line_items.append(line_items_item)

        currency = self.currency

        needed_by = self.needed_by

        quote_import_id = self.quote_import_id

        notes = self.notes

        request_type_id = self.request_type_id

        answers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.answers, Unset):
            answers = []
            for answers_item_data in self.answers:
                answers_item = answers_item_data.to_dict()
                answers.append(answers_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if title is not UNSET:
            field_dict["title"] = title
        if description is not UNSET:
            field_dict["description"] = description
        if cost_center is not UNSET:
            field_dict["costCenter"] = cost_center
        if gl_code is not UNSET:
            field_dict["glCode"] = gl_code
        if supplier is not UNSET:
            field_dict["supplier"] = supplier
        if line_items is not UNSET:
            field_dict["lineItems"] = line_items
        if currency is not UNSET:
            field_dict["currency"] = currency
        if needed_by is not UNSET:
            field_dict["neededBy"] = needed_by
        if quote_import_id is not UNSET:
            field_dict["quoteImportId"] = quote_import_id
        if notes is not UNSET:
            field_dict["notes"] = notes
        if request_type_id is not UNSET:
            field_dict["requestTypeId"] = request_type_id
        if answers is not UNSET:
            field_dict["answers"] = answers

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.purchase_request_answer_input import PurchaseRequestAnswerInput
        from ..models.purchase_request_line_input import PurchaseRequestLineInput
        from ..models.purchase_request_supplier_input import (
            PurchaseRequestSupplierInput,
        )

        d = dict(src_dict)
        title = d.pop("title", UNSET)

        description = d.pop("description", UNSET)

        cost_center = d.pop("costCenter", UNSET)

        gl_code = d.pop("glCode", UNSET)

        _supplier = d.pop("supplier", UNSET)
        supplier: PurchaseRequestSupplierInput | Unset
        if isinstance(_supplier, Unset):
            supplier = UNSET
        else:
            supplier = PurchaseRequestSupplierInput.from_dict(_supplier)

        _line_items = d.pop("lineItems", UNSET)
        line_items: list[PurchaseRequestLineInput] | Unset = UNSET
        if _line_items is not UNSET:
            line_items = []
            for line_items_item_data in _line_items:
                line_items_item = PurchaseRequestLineInput.from_dict(
                    line_items_item_data
                )

                line_items.append(line_items_item)

        currency = d.pop("currency", UNSET)

        needed_by = d.pop("neededBy", UNSET)

        quote_import_id = d.pop("quoteImportId", UNSET)

        notes = d.pop("notes", UNSET)

        request_type_id = d.pop("requestTypeId", UNSET)

        _answers = d.pop("answers", UNSET)
        answers: list[PurchaseRequestAnswerInput] | Unset = UNSET
        if _answers is not UNSET:
            answers = []
            for answers_item_data in _answers:
                answers_item = PurchaseRequestAnswerInput.from_dict(answers_item_data)

                answers.append(answers_item)

        update_purchase_request_input = cls(
            title=title,
            description=description,
            cost_center=cost_center,
            gl_code=gl_code,
            supplier=supplier,
            line_items=line_items,
            currency=currency,
            needed_by=needed_by,
            quote_import_id=quote_import_id,
            notes=notes,
            request_type_id=request_type_id,
            answers=answers,
        )

        update_purchase_request_input.additional_properties = d
        return update_purchase_request_input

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
