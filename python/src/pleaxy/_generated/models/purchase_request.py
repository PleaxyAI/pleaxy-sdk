from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.purchase_request_status import (
    PurchaseRequestStatus,
    check_purchase_request_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_chain import ApprovalChain
    from ..models.budget_check import BudgetCheck
    from ..models.purchase_order_quote_document import PurchaseOrderQuoteDocument
    from ..models.purchase_request_line import PurchaseRequestLine
    from ..models.purchase_request_request_type import PurchaseRequestRequestType
    from ..models.purchase_request_supplier import PurchaseRequestSupplier
    from ..models.questionnaire_field_def import QuestionnaireFieldDef
    from ..models.request_answer import RequestAnswer


T = TypeVar("T", bound="PurchaseRequest")


@_attrs_define
class PurchaseRequest:
    """
    Attributes:
        id (str):
        title (str | Unset):
        description (str | Unset):
        requester_employee_key (str | Unset):
        requester_name (str | Unset):
        cost_center (str | Unset):
        gl_code (str | Unset):
        supplier (PurchaseRequestSupplier | Unset):
        line_items (list[PurchaseRequestLine] | Unset):
        amount (float | Unset):
        currency (str | Unset):
        needed_by (str | Unset):
        quote_document (PurchaseOrderQuoteDocument | Unset):
        notes (str | Unset):
        request_type (PurchaseRequestRequestType | Unset):
        form_fields (list[QuestionnaireFieldDef] | Unset):
        answers (list[RequestAnswer] | Unset):
        status (PurchaseRequestStatus | Unset):
        approval (ApprovalChain | Unset):
        approval_version (float | Unset):
        budget_check (BudgetCheck | Unset):
        po_id (str | Unset):
        po_ids (list[str] | Unset):
        sourcing_event_id (str | Unset):
        rejection_reason (str | Unset):
        created_at (str | Unset):
        updated_at (str | Unset):
        submitted_at (str | Unset):
        decided_at (str | Unset):
        canceled_at (str | Unset):
        canceled_by (str | Unset):
    """

    id: str
    title: str | Unset = UNSET
    description: str | Unset = UNSET
    requester_employee_key: str | Unset = UNSET
    requester_name: str | Unset = UNSET
    cost_center: str | Unset = UNSET
    gl_code: str | Unset = UNSET
    supplier: PurchaseRequestSupplier | Unset = UNSET
    line_items: list[PurchaseRequestLine] | Unset = UNSET
    amount: float | Unset = UNSET
    currency: str | Unset = UNSET
    needed_by: str | Unset = UNSET
    quote_document: PurchaseOrderQuoteDocument | Unset = UNSET
    notes: str | Unset = UNSET
    request_type: PurchaseRequestRequestType | Unset = UNSET
    form_fields: list[QuestionnaireFieldDef] | Unset = UNSET
    answers: list[RequestAnswer] | Unset = UNSET
    status: PurchaseRequestStatus | Unset = UNSET
    approval: ApprovalChain | Unset = UNSET
    approval_version: float | Unset = UNSET
    budget_check: BudgetCheck | Unset = UNSET
    po_id: str | Unset = UNSET
    po_ids: list[str] | Unset = UNSET
    sourcing_event_id: str | Unset = UNSET
    rejection_reason: str | Unset = UNSET
    created_at: str | Unset = UNSET
    updated_at: str | Unset = UNSET
    submitted_at: str | Unset = UNSET
    decided_at: str | Unset = UNSET
    canceled_at: str | Unset = UNSET
    canceled_by: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id = self.id

        title = self.title

        description = self.description

        requester_employee_key = self.requester_employee_key

        requester_name = self.requester_name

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

        amount = self.amount

        currency = self.currency

        needed_by = self.needed_by

        quote_document: dict[str, Any] | Unset = UNSET
        if not isinstance(self.quote_document, Unset):
            quote_document = self.quote_document.to_dict()

        notes = self.notes

        request_type: dict[str, Any] | Unset = UNSET
        if not isinstance(self.request_type, Unset):
            request_type = self.request_type.to_dict()

        form_fields: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.form_fields, Unset):
            form_fields = []
            for form_fields_item_data in self.form_fields:
                form_fields_item = form_fields_item_data.to_dict()
                form_fields.append(form_fields_item)

        answers: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.answers, Unset):
            answers = []
            for answers_item_data in self.answers:
                answers_item = answers_item_data.to_dict()
                answers.append(answers_item)

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        approval: dict[str, Any] | Unset = UNSET
        if not isinstance(self.approval, Unset):
            approval = self.approval.to_dict()

        approval_version = self.approval_version

        budget_check: dict[str, Any] | Unset = UNSET
        if not isinstance(self.budget_check, Unset):
            budget_check = self.budget_check.to_dict()

        po_id = self.po_id

        po_ids: list[str] | Unset = UNSET
        if not isinstance(self.po_ids, Unset):
            po_ids = self.po_ids

        sourcing_event_id = self.sourcing_event_id

        rejection_reason = self.rejection_reason

        created_at = self.created_at

        updated_at = self.updated_at

        submitted_at = self.submitted_at

        decided_at = self.decided_at

        canceled_at = self.canceled_at

        canceled_by = self.canceled_by

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if title is not UNSET:
            field_dict["title"] = title
        if description is not UNSET:
            field_dict["description"] = description
        if requester_employee_key is not UNSET:
            field_dict["requesterEmployeeKey"] = requester_employee_key
        if requester_name is not UNSET:
            field_dict["requesterName"] = requester_name
        if cost_center is not UNSET:
            field_dict["costCenter"] = cost_center
        if gl_code is not UNSET:
            field_dict["glCode"] = gl_code
        if supplier is not UNSET:
            field_dict["supplier"] = supplier
        if line_items is not UNSET:
            field_dict["lineItems"] = line_items
        if amount is not UNSET:
            field_dict["amount"] = amount
        if currency is not UNSET:
            field_dict["currency"] = currency
        if needed_by is not UNSET:
            field_dict["neededBy"] = needed_by
        if quote_document is not UNSET:
            field_dict["quoteDocument"] = quote_document
        if notes is not UNSET:
            field_dict["notes"] = notes
        if request_type is not UNSET:
            field_dict["requestType"] = request_type
        if form_fields is not UNSET:
            field_dict["formFields"] = form_fields
        if answers is not UNSET:
            field_dict["answers"] = answers
        if status is not UNSET:
            field_dict["status"] = status
        if approval is not UNSET:
            field_dict["approval"] = approval
        if approval_version is not UNSET:
            field_dict["approvalVersion"] = approval_version
        if budget_check is not UNSET:
            field_dict["budgetCheck"] = budget_check
        if po_id is not UNSET:
            field_dict["poId"] = po_id
        if po_ids is not UNSET:
            field_dict["poIds"] = po_ids
        if sourcing_event_id is not UNSET:
            field_dict["sourcingEventId"] = sourcing_event_id
        if rejection_reason is not UNSET:
            field_dict["rejectionReason"] = rejection_reason
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if updated_at is not UNSET:
            field_dict["updatedAt"] = updated_at
        if submitted_at is not UNSET:
            field_dict["submittedAt"] = submitted_at
        if decided_at is not UNSET:
            field_dict["decidedAt"] = decided_at
        if canceled_at is not UNSET:
            field_dict["canceledAt"] = canceled_at
        if canceled_by is not UNSET:
            field_dict["canceledBy"] = canceled_by

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.approval_chain import ApprovalChain
        from ..models.budget_check import BudgetCheck
        from ..models.purchase_order_quote_document import PurchaseOrderQuoteDocument
        from ..models.purchase_request_line import PurchaseRequestLine
        from ..models.purchase_request_request_type import PurchaseRequestRequestType
        from ..models.purchase_request_supplier import PurchaseRequestSupplier
        from ..models.questionnaire_field_def import QuestionnaireFieldDef
        from ..models.request_answer import RequestAnswer

        d = dict(src_dict)
        id = d.pop("id")

        title = d.pop("title", UNSET)

        description = d.pop("description", UNSET)

        requester_employee_key = d.pop("requesterEmployeeKey", UNSET)

        requester_name = d.pop("requesterName", UNSET)

        cost_center = d.pop("costCenter", UNSET)

        gl_code = d.pop("glCode", UNSET)

        _supplier = d.pop("supplier", UNSET)
        supplier: PurchaseRequestSupplier | Unset
        if isinstance(_supplier, Unset):
            supplier = UNSET
        else:
            supplier = PurchaseRequestSupplier.from_dict(_supplier)

        _line_items = d.pop("lineItems", UNSET)
        line_items: list[PurchaseRequestLine] | Unset = UNSET
        if _line_items is not UNSET:
            line_items = []
            for line_items_item_data in _line_items:
                line_items_item = PurchaseRequestLine.from_dict(line_items_item_data)

                line_items.append(line_items_item)

        amount = d.pop("amount", UNSET)

        currency = d.pop("currency", UNSET)

        needed_by = d.pop("neededBy", UNSET)

        _quote_document = d.pop("quoteDocument", UNSET)
        quote_document: PurchaseOrderQuoteDocument | Unset
        if isinstance(_quote_document, Unset):
            quote_document = UNSET
        else:
            quote_document = PurchaseOrderQuoteDocument.from_dict(_quote_document)

        notes = d.pop("notes", UNSET)

        _request_type = d.pop("requestType", UNSET)
        request_type: PurchaseRequestRequestType | Unset
        if isinstance(_request_type, Unset):
            request_type = UNSET
        else:
            request_type = PurchaseRequestRequestType.from_dict(_request_type)

        _form_fields = d.pop("formFields", UNSET)
        form_fields: list[QuestionnaireFieldDef] | Unset = UNSET
        if _form_fields is not UNSET:
            form_fields = []
            for form_fields_item_data in _form_fields:
                form_fields_item = QuestionnaireFieldDef.from_dict(
                    form_fields_item_data
                )

                form_fields.append(form_fields_item)

        _answers = d.pop("answers", UNSET)
        answers: list[RequestAnswer] | Unset = UNSET
        if _answers is not UNSET:
            answers = []
            for answers_item_data in _answers:
                answers_item = RequestAnswer.from_dict(answers_item_data)

                answers.append(answers_item)

        _status = d.pop("status", UNSET)
        status: PurchaseRequestStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_purchase_request_status(_status)

        _approval = d.pop("approval", UNSET)
        approval: ApprovalChain | Unset
        if isinstance(_approval, Unset):
            approval = UNSET
        else:
            approval = ApprovalChain.from_dict(_approval)

        approval_version = d.pop("approvalVersion", UNSET)

        _budget_check = d.pop("budgetCheck", UNSET)
        budget_check: BudgetCheck | Unset
        if isinstance(_budget_check, Unset):
            budget_check = UNSET
        else:
            budget_check = BudgetCheck.from_dict(_budget_check)

        po_id = d.pop("poId", UNSET)

        po_ids = cast(list[str], d.pop("poIds", UNSET))

        sourcing_event_id = d.pop("sourcingEventId", UNSET)

        rejection_reason = d.pop("rejectionReason", UNSET)

        created_at = d.pop("createdAt", UNSET)

        updated_at = d.pop("updatedAt", UNSET)

        submitted_at = d.pop("submittedAt", UNSET)

        decided_at = d.pop("decidedAt", UNSET)

        canceled_at = d.pop("canceledAt", UNSET)

        canceled_by = d.pop("canceledBy", UNSET)

        purchase_request = cls(
            id=id,
            title=title,
            description=description,
            requester_employee_key=requester_employee_key,
            requester_name=requester_name,
            cost_center=cost_center,
            gl_code=gl_code,
            supplier=supplier,
            line_items=line_items,
            amount=amount,
            currency=currency,
            needed_by=needed_by,
            quote_document=quote_document,
            notes=notes,
            request_type=request_type,
            form_fields=form_fields,
            answers=answers,
            status=status,
            approval=approval,
            approval_version=approval_version,
            budget_check=budget_check,
            po_id=po_id,
            po_ids=po_ids,
            sourcing_event_id=sourcing_event_id,
            rejection_reason=rejection_reason,
            created_at=created_at,
            updated_at=updated_at,
            submitted_at=submitted_at,
            decided_at=decided_at,
            canceled_at=canceled_at,
            canceled_by=canceled_by,
        )

        purchase_request.additional_properties = d
        return purchase_request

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
