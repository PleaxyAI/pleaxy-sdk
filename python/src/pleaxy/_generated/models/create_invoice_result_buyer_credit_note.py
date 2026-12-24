from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.create_invoice_result_buyer_credit_note_cloud_provider import (
    CreateInvoiceResultBuyerCreditNoteCloudProvider,
    check_create_invoice_result_buyer_credit_note_cloud_provider,
)
from ..models.create_invoice_result_buyer_credit_note_document_type import (
    CreateInvoiceResultBuyerCreditNoteDocumentType,
    check_create_invoice_result_buyer_credit_note_document_type,
)
from ..models.create_invoice_result_buyer_credit_note_entered_by import (
    CreateInvoiceResultBuyerCreditNoteEnteredBy,
    check_create_invoice_result_buyer_credit_note_entered_by,
)
from ..models.create_invoice_result_buyer_credit_note_reason import (
    CreateInvoiceResultBuyerCreditNoteReason,
    check_create_invoice_result_buyer_credit_note_reason,
)
from ..models.create_invoice_result_buyer_credit_note_source import (
    CreateInvoiceResultBuyerCreditNoteSource,
    check_create_invoice_result_buyer_credit_note_source,
)
from ..models.create_invoice_result_buyer_credit_note_status import (
    CreateInvoiceResultBuyerCreditNoteStatus,
    check_create_invoice_result_buyer_credit_note_status,
)
from ..models.create_invoice_result_buyer_credit_note_submitted_format import (
    CreateInvoiceResultBuyerCreditNoteSubmittedFormat,
    check_create_invoice_result_buyer_credit_note_submitted_format,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.create_invoice_result_buyer_credit_note_exports_item import (
        CreateInvoiceResultBuyerCreditNoteExportsItem,
    )
    from ..models.create_invoice_result_buyer_credit_note_po_effect_type_0 import (
        CreateInvoiceResultBuyerCreditNotePoEffectType0,
    )
    from ..models.create_invoice_result_buyer_credit_note_po_effect_type_1 import (
        CreateInvoiceResultBuyerCreditNotePoEffectType1,
    )
    from ..models.create_invoice_result_buyer_credit_note_rejection import (
        CreateInvoiceResultBuyerCreditNoteRejection,
    )
    from ..models.credit_note_application import CreditNoteApplication
    from ..models.credit_note_history_entry import CreditNoteHistoryEntry
    from ..models.invoice_adjustment import InvoiceAdjustment
    from ..models.invoice_breakdown_entry import InvoiceBreakdownEntry
    from ..models.invoice_line_item import InvoiceLineItem
    from ..models.invoice_source_document import InvoiceSourceDocument


T = TypeVar("T", bound="CreateInvoiceResultBuyerCreditNote")


@_attrs_define
class CreateInvoiceResultBuyerCreditNote:
    """
    Attributes:
        id (str):
        supplier (str | Unset):
        buyer_org_id (str | Unset):
        supplier_org_id (str | Unset):
        status (CreateInvoiceResultBuyerCreditNoteStatus | Unset):
        created_at (str | Unset):
        cloud_provider (CreateInvoiceResultBuyerCreditNoteCloudProvider | Unset):
        amount (float | Unset):
        supplier_connection_id (str | Unset):
        currency (str | Unset):
        invoice_id (str | Unset):
        buyer_org_name (str | Unset):
        line_items (list[InvoiceLineItem] | Unset):
        version (float | Unset):
        po (str | Unset):
        po_line_no (float | Unset):
        rejection (CreateInvoiceResultBuyerCreditNoteRejection | Unset):
        source (CreateInvoiceResultBuyerCreditNoteSource | Unset):
        entered_by (CreateInvoiceResultBuyerCreditNoteEnteredBy | Unset):
        submitted_format (CreateInvoiceResultBuyerCreditNoteSubmittedFormat | Unset):
        issued_in_billing_software (bool | Unset):
        submitted_by (str | Unset):
        external_invoice_number (str | Unset):
        adjustments (list[InvoiceAdjustment] | Unset):
        tax_amount (float | Unset):
        tax_breakdown (list[InvoiceBreakdownEntry] | Unset):
        source_document (InvoiceSourceDocument | Unset):
        note (str | Unset):
        external_credit_note_number (str | Unset):
        issue_date (str | Unset):
        reason (CreateInvoiceResultBuyerCreditNoteReason | Unset):
        corrects_billing (bool | Unset):
        refunded (float | Unset):
        accepted_at (str | Unset):
        accepted_by_name (str | Unset):
        auto_accepted (bool | Unset):
        po_effect (CreateInvoiceResultBuyerCreditNotePoEffectType0 | CreateInvoiceResultBuyerCreditNotePoEffectType1 |
            Unset):
        applications (list[CreditNoteApplication] | Unset):
        exports (list[CreateInvoiceResultBuyerCreditNoteExportsItem] | Unset):
        history (list[CreditNoteHistoryEntry] | Unset):
        remaining (float | Unset):
        has_pdf (bool | Unset):
        document_type (CreateInvoiceResultBuyerCreditNoteDocumentType | Unset):
    """

    id: str
    supplier: str | Unset = UNSET
    buyer_org_id: str | Unset = UNSET
    supplier_org_id: str | Unset = UNSET
    status: CreateInvoiceResultBuyerCreditNoteStatus | Unset = UNSET
    created_at: str | Unset = UNSET
    cloud_provider: CreateInvoiceResultBuyerCreditNoteCloudProvider | Unset = UNSET
    amount: float | Unset = UNSET
    supplier_connection_id: str | Unset = UNSET
    currency: str | Unset = UNSET
    invoice_id: str | Unset = UNSET
    buyer_org_name: str | Unset = UNSET
    line_items: list[InvoiceLineItem] | Unset = UNSET
    version: float | Unset = UNSET
    po: str | Unset = UNSET
    po_line_no: float | Unset = UNSET
    rejection: CreateInvoiceResultBuyerCreditNoteRejection | Unset = UNSET
    source: CreateInvoiceResultBuyerCreditNoteSource | Unset = UNSET
    entered_by: CreateInvoiceResultBuyerCreditNoteEnteredBy | Unset = UNSET
    submitted_format: CreateInvoiceResultBuyerCreditNoteSubmittedFormat | Unset = UNSET
    issued_in_billing_software: bool | Unset = UNSET
    submitted_by: str | Unset = UNSET
    external_invoice_number: str | Unset = UNSET
    adjustments: list[InvoiceAdjustment] | Unset = UNSET
    tax_amount: float | Unset = UNSET
    tax_breakdown: list[InvoiceBreakdownEntry] | Unset = UNSET
    source_document: InvoiceSourceDocument | Unset = UNSET
    note: str | Unset = UNSET
    external_credit_note_number: str | Unset = UNSET
    issue_date: str | Unset = UNSET
    reason: CreateInvoiceResultBuyerCreditNoteReason | Unset = UNSET
    corrects_billing: bool | Unset = UNSET
    refunded: float | Unset = UNSET
    accepted_at: str | Unset = UNSET
    accepted_by_name: str | Unset = UNSET
    auto_accepted: bool | Unset = UNSET
    po_effect: (
        CreateInvoiceResultBuyerCreditNotePoEffectType0
        | CreateInvoiceResultBuyerCreditNotePoEffectType1
        | Unset
    ) = UNSET
    applications: list[CreditNoteApplication] | Unset = UNSET
    exports: list[CreateInvoiceResultBuyerCreditNoteExportsItem] | Unset = UNSET
    history: list[CreditNoteHistoryEntry] | Unset = UNSET
    remaining: float | Unset = UNSET
    has_pdf: bool | Unset = UNSET
    document_type: CreateInvoiceResultBuyerCreditNoteDocumentType | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.create_invoice_result_buyer_credit_note_po_effect_type_0 import (
            CreateInvoiceResultBuyerCreditNotePoEffectType0,
        )

        id = self.id

        supplier = self.supplier

        buyer_org_id = self.buyer_org_id

        supplier_org_id = self.supplier_org_id

        status: str | Unset = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        created_at = self.created_at

        cloud_provider: str | Unset = UNSET
        if not isinstance(self.cloud_provider, Unset):
            cloud_provider = self.cloud_provider

        amount = self.amount

        supplier_connection_id = self.supplier_connection_id

        currency = self.currency

        invoice_id = self.invoice_id

        buyer_org_name = self.buyer_org_name

        line_items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.line_items, Unset):
            line_items = []
            for line_items_item_data in self.line_items:
                line_items_item = line_items_item_data.to_dict()
                line_items.append(line_items_item)

        version = self.version

        po = self.po

        po_line_no = self.po_line_no

        rejection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rejection, Unset):
            rejection = self.rejection.to_dict()

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        entered_by: str | Unset = UNSET
        if not isinstance(self.entered_by, Unset):
            entered_by = self.entered_by

        submitted_format: str | Unset = UNSET
        if not isinstance(self.submitted_format, Unset):
            submitted_format = self.submitted_format

        issued_in_billing_software = self.issued_in_billing_software

        submitted_by = self.submitted_by

        external_invoice_number = self.external_invoice_number

        adjustments: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.adjustments, Unset):
            adjustments = []
            for adjustments_item_data in self.adjustments:
                adjustments_item = adjustments_item_data.to_dict()
                adjustments.append(adjustments_item)

        tax_amount = self.tax_amount

        tax_breakdown: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.tax_breakdown, Unset):
            tax_breakdown = []
            for tax_breakdown_item_data in self.tax_breakdown:
                tax_breakdown_item = tax_breakdown_item_data.to_dict()
                tax_breakdown.append(tax_breakdown_item)

        source_document: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source_document, Unset):
            source_document = self.source_document.to_dict()

        note = self.note

        external_credit_note_number = self.external_credit_note_number

        issue_date = self.issue_date

        reason: str | Unset = UNSET
        if not isinstance(self.reason, Unset):
            reason = self.reason

        corrects_billing = self.corrects_billing

        refunded = self.refunded

        accepted_at = self.accepted_at

        accepted_by_name = self.accepted_by_name

        auto_accepted = self.auto_accepted

        po_effect: dict[str, Any] | Unset
        if isinstance(self.po_effect, Unset):
            po_effect = UNSET
        elif isinstance(
            self.po_effect, CreateInvoiceResultBuyerCreditNotePoEffectType0
        ):
            po_effect = self.po_effect.to_dict()
        else:
            po_effect = self.po_effect.to_dict()

        applications: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.applications, Unset):
            applications = []
            for applications_item_data in self.applications:
                applications_item = applications_item_data.to_dict()
                applications.append(applications_item)

        exports: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.exports, Unset):
            exports = []
            for exports_item_data in self.exports:
                exports_item = exports_item_data.to_dict()
                exports.append(exports_item)

        history: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.history, Unset):
            history = []
            for history_item_data in self.history:
                history_item = history_item_data.to_dict()
                history.append(history_item)

        remaining = self.remaining

        has_pdf = self.has_pdf

        document_type: str | Unset = UNSET
        if not isinstance(self.document_type, Unset):
            document_type = self.document_type

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if supplier is not UNSET:
            field_dict["supplier"] = supplier
        if buyer_org_id is not UNSET:
            field_dict["buyerOrgId"] = buyer_org_id
        if supplier_org_id is not UNSET:
            field_dict["supplierOrgId"] = supplier_org_id
        if status is not UNSET:
            field_dict["status"] = status
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if cloud_provider is not UNSET:
            field_dict["cloudProvider"] = cloud_provider
        if amount is not UNSET:
            field_dict["amount"] = amount
        if supplier_connection_id is not UNSET:
            field_dict["supplierConnectionId"] = supplier_connection_id
        if currency is not UNSET:
            field_dict["currency"] = currency
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if buyer_org_name is not UNSET:
            field_dict["buyerOrgName"] = buyer_org_name
        if line_items is not UNSET:
            field_dict["lineItems"] = line_items
        if version is not UNSET:
            field_dict["version"] = version
        if po is not UNSET:
            field_dict["po"] = po
        if po_line_no is not UNSET:
            field_dict["poLineNo"] = po_line_no
        if rejection is not UNSET:
            field_dict["rejection"] = rejection
        if source is not UNSET:
            field_dict["source"] = source
        if entered_by is not UNSET:
            field_dict["enteredBy"] = entered_by
        if submitted_format is not UNSET:
            field_dict["submittedFormat"] = submitted_format
        if issued_in_billing_software is not UNSET:
            field_dict["issuedInBillingSoftware"] = issued_in_billing_software
        if submitted_by is not UNSET:
            field_dict["submittedBy"] = submitted_by
        if external_invoice_number is not UNSET:
            field_dict["externalInvoiceNumber"] = external_invoice_number
        if adjustments is not UNSET:
            field_dict["adjustments"] = adjustments
        if tax_amount is not UNSET:
            field_dict["taxAmount"] = tax_amount
        if tax_breakdown is not UNSET:
            field_dict["taxBreakdown"] = tax_breakdown
        if source_document is not UNSET:
            field_dict["sourceDocument"] = source_document
        if note is not UNSET:
            field_dict["note"] = note
        if external_credit_note_number is not UNSET:
            field_dict["externalCreditNoteNumber"] = external_credit_note_number
        if issue_date is not UNSET:
            field_dict["issueDate"] = issue_date
        if reason is not UNSET:
            field_dict["reason"] = reason
        if corrects_billing is not UNSET:
            field_dict["correctsBilling"] = corrects_billing
        if refunded is not UNSET:
            field_dict["refunded"] = refunded
        if accepted_at is not UNSET:
            field_dict["acceptedAt"] = accepted_at
        if accepted_by_name is not UNSET:
            field_dict["acceptedByName"] = accepted_by_name
        if auto_accepted is not UNSET:
            field_dict["autoAccepted"] = auto_accepted
        if po_effect is not UNSET:
            field_dict["poEffect"] = po_effect
        if applications is not UNSET:
            field_dict["applications"] = applications
        if exports is not UNSET:
            field_dict["exports"] = exports
        if history is not UNSET:
            field_dict["history"] = history
        if remaining is not UNSET:
            field_dict["remaining"] = remaining
        if has_pdf is not UNSET:
            field_dict["hasPdf"] = has_pdf
        if document_type is not UNSET:
            field_dict["documentType"] = document_type

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.create_invoice_result_buyer_credit_note_exports_item import (
            CreateInvoiceResultBuyerCreditNoteExportsItem,
        )
        from ..models.create_invoice_result_buyer_credit_note_po_effect_type_0 import (
            CreateInvoiceResultBuyerCreditNotePoEffectType0,
        )
        from ..models.create_invoice_result_buyer_credit_note_po_effect_type_1 import (
            CreateInvoiceResultBuyerCreditNotePoEffectType1,
        )
        from ..models.create_invoice_result_buyer_credit_note_rejection import (
            CreateInvoiceResultBuyerCreditNoteRejection,
        )
        from ..models.credit_note_application import CreditNoteApplication
        from ..models.credit_note_history_entry import CreditNoteHistoryEntry
        from ..models.invoice_adjustment import InvoiceAdjustment
        from ..models.invoice_breakdown_entry import InvoiceBreakdownEntry
        from ..models.invoice_line_item import InvoiceLineItem
        from ..models.invoice_source_document import InvoiceSourceDocument

        d = dict(src_dict)
        id = d.pop("id")

        supplier = d.pop("supplier", UNSET)

        buyer_org_id = d.pop("buyerOrgId", UNSET)

        supplier_org_id = d.pop("supplierOrgId", UNSET)

        _status = d.pop("status", UNSET)
        status: CreateInvoiceResultBuyerCreditNoteStatus | Unset
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_create_invoice_result_buyer_credit_note_status(_status)

        created_at = d.pop("createdAt", UNSET)

        _cloud_provider = d.pop("cloudProvider", UNSET)
        cloud_provider: CreateInvoiceResultBuyerCreditNoteCloudProvider | Unset
        if isinstance(_cloud_provider, Unset):
            cloud_provider = UNSET
        else:
            cloud_provider = (
                check_create_invoice_result_buyer_credit_note_cloud_provider(
                    _cloud_provider
                )
            )

        amount = d.pop("amount", UNSET)

        supplier_connection_id = d.pop("supplierConnectionId", UNSET)

        currency = d.pop("currency", UNSET)

        invoice_id = d.pop("invoiceId", UNSET)

        buyer_org_name = d.pop("buyerOrgName", UNSET)

        _line_items = d.pop("lineItems", UNSET)
        line_items: list[InvoiceLineItem] | Unset = UNSET
        if _line_items is not UNSET:
            line_items = []
            for line_items_item_data in _line_items:
                line_items_item = InvoiceLineItem.from_dict(line_items_item_data)

                line_items.append(line_items_item)

        version = d.pop("version", UNSET)

        po = d.pop("po", UNSET)

        po_line_no = d.pop("poLineNo", UNSET)

        _rejection = d.pop("rejection", UNSET)
        rejection: CreateInvoiceResultBuyerCreditNoteRejection | Unset
        if isinstance(_rejection, Unset):
            rejection = UNSET
        else:
            rejection = CreateInvoiceResultBuyerCreditNoteRejection.from_dict(
                _rejection
            )

        _source = d.pop("source", UNSET)
        source: CreateInvoiceResultBuyerCreditNoteSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_create_invoice_result_buyer_credit_note_source(_source)

        _entered_by = d.pop("enteredBy", UNSET)
        entered_by: CreateInvoiceResultBuyerCreditNoteEnteredBy | Unset
        if isinstance(_entered_by, Unset):
            entered_by = UNSET
        else:
            entered_by = check_create_invoice_result_buyer_credit_note_entered_by(
                _entered_by
            )

        _submitted_format = d.pop("submittedFormat", UNSET)
        submitted_format: CreateInvoiceResultBuyerCreditNoteSubmittedFormat | Unset
        if isinstance(_submitted_format, Unset):
            submitted_format = UNSET
        else:
            submitted_format = (
                check_create_invoice_result_buyer_credit_note_submitted_format(
                    _submitted_format
                )
            )

        issued_in_billing_software = d.pop("issuedInBillingSoftware", UNSET)

        submitted_by = d.pop("submittedBy", UNSET)

        external_invoice_number = d.pop("externalInvoiceNumber", UNSET)

        _adjustments = d.pop("adjustments", UNSET)
        adjustments: list[InvoiceAdjustment] | Unset = UNSET
        if _adjustments is not UNSET:
            adjustments = []
            for adjustments_item_data in _adjustments:
                adjustments_item = InvoiceAdjustment.from_dict(adjustments_item_data)

                adjustments.append(adjustments_item)

        tax_amount = d.pop("taxAmount", UNSET)

        _tax_breakdown = d.pop("taxBreakdown", UNSET)
        tax_breakdown: list[InvoiceBreakdownEntry] | Unset = UNSET
        if _tax_breakdown is not UNSET:
            tax_breakdown = []
            for tax_breakdown_item_data in _tax_breakdown:
                tax_breakdown_item = InvoiceBreakdownEntry.from_dict(
                    tax_breakdown_item_data
                )

                tax_breakdown.append(tax_breakdown_item)

        _source_document = d.pop("sourceDocument", UNSET)
        source_document: InvoiceSourceDocument | Unset
        if isinstance(_source_document, Unset):
            source_document = UNSET
        else:
            source_document = InvoiceSourceDocument.from_dict(_source_document)

        note = d.pop("note", UNSET)

        external_credit_note_number = d.pop("externalCreditNoteNumber", UNSET)

        issue_date = d.pop("issueDate", UNSET)

        _reason = d.pop("reason", UNSET)
        reason: CreateInvoiceResultBuyerCreditNoteReason | Unset
        if isinstance(_reason, Unset):
            reason = UNSET
        else:
            reason = check_create_invoice_result_buyer_credit_note_reason(_reason)

        corrects_billing = d.pop("correctsBilling", UNSET)

        refunded = d.pop("refunded", UNSET)

        accepted_at = d.pop("acceptedAt", UNSET)

        accepted_by_name = d.pop("acceptedByName", UNSET)

        auto_accepted = d.pop("autoAccepted", UNSET)

        def _parse_po_effect(
            data: object,
        ) -> (
            CreateInvoiceResultBuyerCreditNotePoEffectType0
            | CreateInvoiceResultBuyerCreditNotePoEffectType1
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                po_effect_type_0 = (
                    CreateInvoiceResultBuyerCreditNotePoEffectType0.from_dict(data)
                )

                return po_effect_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            po_effect_type_1 = (
                CreateInvoiceResultBuyerCreditNotePoEffectType1.from_dict(data)
            )

            return po_effect_type_1

        po_effect = _parse_po_effect(d.pop("poEffect", UNSET))

        _applications = d.pop("applications", UNSET)
        applications: list[CreditNoteApplication] | Unset = UNSET
        if _applications is not UNSET:
            applications = []
            for applications_item_data in _applications:
                applications_item = CreditNoteApplication.from_dict(
                    applications_item_data
                )

                applications.append(applications_item)

        _exports = d.pop("exports", UNSET)
        exports: list[CreateInvoiceResultBuyerCreditNoteExportsItem] | Unset = UNSET
        if _exports is not UNSET:
            exports = []
            for exports_item_data in _exports:
                exports_item = CreateInvoiceResultBuyerCreditNoteExportsItem.from_dict(
                    exports_item_data
                )

                exports.append(exports_item)

        _history = d.pop("history", UNSET)
        history: list[CreditNoteHistoryEntry] | Unset = UNSET
        if _history is not UNSET:
            history = []
            for history_item_data in _history:
                history_item = CreditNoteHistoryEntry.from_dict(history_item_data)

                history.append(history_item)

        remaining = d.pop("remaining", UNSET)

        has_pdf = d.pop("hasPdf", UNSET)

        _document_type = d.pop("documentType", UNSET)
        document_type: CreateInvoiceResultBuyerCreditNoteDocumentType | Unset
        if isinstance(_document_type, Unset):
            document_type = UNSET
        else:
            document_type = check_create_invoice_result_buyer_credit_note_document_type(
                _document_type
            )

        create_invoice_result_buyer_credit_note = cls(
            id=id,
            supplier=supplier,
            buyer_org_id=buyer_org_id,
            supplier_org_id=supplier_org_id,
            status=status,
            created_at=created_at,
            cloud_provider=cloud_provider,
            amount=amount,
            supplier_connection_id=supplier_connection_id,
            currency=currency,
            invoice_id=invoice_id,
            buyer_org_name=buyer_org_name,
            line_items=line_items,
            version=version,
            po=po,
            po_line_no=po_line_no,
            rejection=rejection,
            source=source,
            entered_by=entered_by,
            submitted_format=submitted_format,
            issued_in_billing_software=issued_in_billing_software,
            submitted_by=submitted_by,
            external_invoice_number=external_invoice_number,
            adjustments=adjustments,
            tax_amount=tax_amount,
            tax_breakdown=tax_breakdown,
            source_document=source_document,
            note=note,
            external_credit_note_number=external_credit_note_number,
            issue_date=issue_date,
            reason=reason,
            corrects_billing=corrects_billing,
            refunded=refunded,
            accepted_at=accepted_at,
            accepted_by_name=accepted_by_name,
            auto_accepted=auto_accepted,
            po_effect=po_effect,
            applications=applications,
            exports=exports,
            history=history,
            remaining=remaining,
            has_pdf=has_pdf,
            document_type=document_type,
        )

        create_invoice_result_buyer_credit_note.additional_properties = d
        return create_invoice_result_buyer_credit_note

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
