from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.invoice_status_view_cxml_status import (
    InvoiceStatusViewCxmlStatus,
    check_invoice_status_view_cxml_status,
)
from ..models.invoice_status_view_document_type import (
    InvoiceStatusViewDocumentType,
    check_invoice_status_view_document_type,
)
from ..models.invoice_status_view_query_reason import (
    InvoiceStatusViewQueryReason,
    check_invoice_status_view_query_reason,
)
from ..models.invoice_status_view_response_code import (
    InvoiceStatusViewResponseCode,
    check_invoice_status_view_response_code,
)
from ..models.invoice_status_view_status import (
    InvoiceStatusViewStatus,
    check_invoice_status_view_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.invoice_status_view_amount_due import InvoiceStatusViewAmountDue
    from ..models.invoice_status_view_rejection import InvoiceStatusViewRejection
    from ..models.invoice_status_view_total import InvoiceStatusViewTotal


T = TypeVar("T", bound="InvoiceStatusView")


@_attrs_define
class InvoiceStatusView:
    """
    Attributes:
        invoice_id (str | Unset):
        invoice_number (str | Unset):
        document_type (InvoiceStatusViewDocumentType | Unset):
        buyer_workspace_id (str | Unset):
        purchase_order_id (str | Unset):
        status (InvoiceStatusViewStatus | Unset):
        response_code (InvoiceStatusViewResponseCode | Unset):
        cxml_status (InvoiceStatusViewCxmlStatus | Unset):
        query_reason (InvoiceStatusViewQueryReason | Unset):
        rejection (InvoiceStatusViewRejection | Unset):
        replaced_by_invoice_ids (list[str] | Unset):
        issue_date (str | Unset):
        received_at (str | Unset):
        due_date (str | Unset):
        total (InvoiceStatusViewTotal | Unset):
        amount_due (InvoiceStatusViewAmountDue | Unset):
        paid (bool | Unset):
        paid_at (str | Unset):
    """

    invoice_id: str | Unset = UNSET
    invoice_number: str | Unset = UNSET
    document_type: InvoiceStatusViewDocumentType | Unset = UNSET
    buyer_workspace_id: str | Unset = UNSET
    purchase_order_id: str | Unset = UNSET
    status: InvoiceStatusViewStatus | Unset = UNSET
    response_code: InvoiceStatusViewResponseCode | Unset = UNSET
    cxml_status: InvoiceStatusViewCxmlStatus | Unset = UNSET
    query_reason: InvoiceStatusViewQueryReason | Unset = UNSET
    rejection: InvoiceStatusViewRejection | Unset = UNSET
    replaced_by_invoice_ids: list[str] | Unset = UNSET
    issue_date: str | Unset = UNSET
    received_at: str | Unset = UNSET
    due_date: str | Unset = UNSET
    total: InvoiceStatusViewTotal | Unset = UNSET
    amount_due: InvoiceStatusViewAmountDue | Unset = UNSET
    paid: bool | Unset = UNSET
    paid_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        invoice_id = self.invoice_id

        invoice_number = self.invoice_number

        document_type: str | Unset = UNSET
        if not isinstance(self.document_type, Unset):
            document_type = self.document_type

        buyer_workspace_id = self.buyer_workspace_id

        purchase_order_id = self.purchase_order_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        response_code: str | Unset = UNSET
        if not isinstance(self.response_code, Unset):
            response_code = self.response_code

        cxml_status: str | Unset = UNSET
        if not isinstance(self.cxml_status, Unset):
            cxml_status = self.cxml_status

        query_reason: str | Unset = UNSET
        if not isinstance(self.query_reason, Unset):
            query_reason = self.query_reason

        rejection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rejection, Unset):
            rejection = self.rejection.to_dict()

        replaced_by_invoice_ids: list[str] | Unset = UNSET
        if not isinstance(self.replaced_by_invoice_ids, Unset):
            replaced_by_invoice_ids = self.replaced_by_invoice_ids

        issue_date = self.issue_date

        received_at = self.received_at

        due_date = self.due_date

        total: dict[str, Any] | Unset = UNSET
        if not isinstance(self.total, Unset):
            total = self.total.to_dict()

        amount_due: dict[str, Any] | Unset = UNSET
        if not isinstance(self.amount_due, Unset):
            amount_due = self.amount_due.to_dict()

        paid = self.paid

        paid_at = self.paid_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if invoice_number is not UNSET:
            field_dict["invoiceNumber"] = invoice_number
        if document_type is not UNSET:
            field_dict["documentType"] = document_type
        if buyer_workspace_id is not UNSET:
            field_dict["buyerWorkspaceId"] = buyer_workspace_id
        if purchase_order_id is not UNSET:
            field_dict["purchaseOrderId"] = purchase_order_id
        if status is not UNSET:
            field_dict["status"] = status
        if response_code is not UNSET:
            field_dict["responseCode"] = response_code
        if cxml_status is not UNSET:
            field_dict["cxmlStatus"] = cxml_status
        if query_reason is not UNSET:
            field_dict["queryReason"] = query_reason
        if rejection is not UNSET:
            field_dict["rejection"] = rejection
        if replaced_by_invoice_ids is not UNSET:
            field_dict["replacedByInvoiceIds"] = replaced_by_invoice_ids
        if issue_date is not UNSET:
            field_dict["issueDate"] = issue_date
        if received_at is not UNSET:
            field_dict["receivedAt"] = received_at
        if due_date is not UNSET:
            field_dict["dueDate"] = due_date
        if total is not UNSET:
            field_dict["total"] = total
        if amount_due is not UNSET:
            field_dict["amountDue"] = amount_due
        if paid is not UNSET:
            field_dict["paid"] = paid
        if paid_at is not UNSET:
            field_dict["paidAt"] = paid_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.invoice_status_view_amount_due import InvoiceStatusViewAmountDue
        from ..models.invoice_status_view_rejection import InvoiceStatusViewRejection
        from ..models.invoice_status_view_total import InvoiceStatusViewTotal

        d = dict(src_dict)
        invoice_id = d.pop("invoiceId", UNSET)

        invoice_number = d.pop("invoiceNumber", UNSET)

        _document_type = d.pop("documentType", UNSET)
        document_type: InvoiceStatusViewDocumentType | Unset
        if isinstance(_document_type, Unset):
            document_type = UNSET
        else:
            document_type = check_invoice_status_view_document_type(_document_type)

        buyer_workspace_id = d.pop("buyerWorkspaceId", UNSET)

        purchase_order_id = d.pop("purchaseOrderId", UNSET)

        _status = d.pop("status", UNSET)
        status: InvoiceStatusViewStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_invoice_status_view_status(_status)

        _response_code = d.pop("responseCode", UNSET)
        response_code: InvoiceStatusViewResponseCode | Unset
        if isinstance(_response_code, Unset):
            response_code = UNSET
        else:
            response_code = check_invoice_status_view_response_code(_response_code)

        _cxml_status = d.pop("cxmlStatus", UNSET)
        cxml_status: InvoiceStatusViewCxmlStatus | Unset
        if isinstance(_cxml_status, Unset):
            cxml_status = UNSET
        else:
            cxml_status = check_invoice_status_view_cxml_status(_cxml_status)

        _query_reason = d.pop("queryReason", UNSET)
        query_reason: InvoiceStatusViewQueryReason | Unset
        if isinstance(_query_reason, Unset):
            query_reason = UNSET
        else:
            query_reason = check_invoice_status_view_query_reason(_query_reason)

        _rejection = d.pop("rejection", UNSET)
        rejection: InvoiceStatusViewRejection | Unset
        if isinstance(_rejection, Unset):
            rejection = UNSET
        else:
            rejection = InvoiceStatusViewRejection.from_dict(_rejection)

        replaced_by_invoice_ids = cast(list[str], d.pop("replacedByInvoiceIds", UNSET))

        issue_date = d.pop("issueDate", UNSET)

        received_at = d.pop("receivedAt", UNSET)

        due_date = d.pop("dueDate", UNSET)

        _total = d.pop("total", UNSET)
        total: InvoiceStatusViewTotal | Unset
        if isinstance(_total, Unset):
            total = UNSET
        else:
            total = InvoiceStatusViewTotal.from_dict(_total)

        _amount_due = d.pop("amountDue", UNSET)
        amount_due: InvoiceStatusViewAmountDue | Unset
        if isinstance(_amount_due, Unset):
            amount_due = UNSET
        else:
            amount_due = InvoiceStatusViewAmountDue.from_dict(_amount_due)

        paid = d.pop("paid", UNSET)

        paid_at = d.pop("paidAt", UNSET)

        invoice_status_view = cls(
            invoice_id=invoice_id,
            invoice_number=invoice_number,
            document_type=document_type,
            buyer_workspace_id=buyer_workspace_id,
            purchase_order_id=purchase_order_id,
            status=status,
            response_code=response_code,
            cxml_status=cxml_status,
            query_reason=query_reason,
            rejection=rejection,
            replaced_by_invoice_ids=replaced_by_invoice_ids,
            issue_date=issue_date,
            received_at=received_at,
            due_date=due_date,
            total=total,
            amount_due=amount_due,
            paid=paid,
            paid_at=paid_at,
        )

        invoice_status_view.additional_properties = d
        return invoice_status_view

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
