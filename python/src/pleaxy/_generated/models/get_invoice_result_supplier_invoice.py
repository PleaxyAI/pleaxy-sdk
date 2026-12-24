from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.get_invoice_result_supplier_invoice_cloud_provider import (
    GetInvoiceResultSupplierInvoiceCloudProvider,
    check_get_invoice_result_supplier_invoice_cloud_provider,
)
from ..models.get_invoice_result_supplier_invoice_document_type import (
    GetInvoiceResultSupplierInvoiceDocumentType,
    check_get_invoice_result_supplier_invoice_document_type,
)
from ..models.get_invoice_result_supplier_invoice_due_date_source import (
    GetInvoiceResultSupplierInvoiceDueDateSource,
    check_get_invoice_result_supplier_invoice_due_date_source,
)
from ..models.get_invoice_result_supplier_invoice_entered_by import (
    GetInvoiceResultSupplierInvoiceEnteredBy,
    check_get_invoice_result_supplier_invoice_entered_by,
)
from ..models.get_invoice_result_supplier_invoice_invoice_kind import (
    GetInvoiceResultSupplierInvoiceInvoiceKind,
    check_get_invoice_result_supplier_invoice_invoice_kind,
)
from ..models.get_invoice_result_supplier_invoice_match_status import (
    GetInvoiceResultSupplierInvoiceMatchStatus,
    check_get_invoice_result_supplier_invoice_match_status,
)
from ..models.get_invoice_result_supplier_invoice_payment_route import (
    GetInvoiceResultSupplierInvoicePaymentRoute,
    check_get_invoice_result_supplier_invoice_payment_route,
)
from ..models.get_invoice_result_supplier_invoice_source import (
    GetInvoiceResultSupplierInvoiceSource,
    check_get_invoice_result_supplier_invoice_source,
)
from ..models.get_invoice_result_supplier_invoice_submitted_format import (
    GetInvoiceResultSupplierInvoiceSubmittedFormat,
    check_get_invoice_result_supplier_invoice_submitted_format,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.e_invoice_summary import EInvoiceSummary
    from ..models.get_invoice_result_supplier_invoice_party_details import (
        GetInvoiceResultSupplierInvoicePartyDetails,
    )
    from ..models.get_invoice_result_supplier_invoice_payment_type_0 import (
        GetInvoiceResultSupplierInvoicePaymentType0,
    )
    from ..models.get_invoice_result_supplier_invoice_payment_type_1 import (
        GetInvoiceResultSupplierInvoicePaymentType1,
    )
    from ..models.get_invoice_result_supplier_invoice_withdrawn_payment_type_0 import (
        GetInvoiceResultSupplierInvoiceWithdrawnPaymentType0,
    )
    from ..models.get_invoice_result_supplier_invoice_withdrawn_payment_type_1 import (
        GetInvoiceResultSupplierInvoiceWithdrawnPaymentType1,
    )
    from ..models.invoice_adjustment import InvoiceAdjustment
    from ..models.invoice_base_currency_amount import InvoiceBaseCurrencyAmount
    from ..models.invoice_breakdown_entry import InvoiceBreakdownEntry
    from ..models.invoice_credit_application import InvoiceCreditApplication
    from ..models.invoice_currency_amount import InvoiceCurrencyAmount
    from ..models.invoice_deduction import InvoiceDeduction
    from ..models.invoice_duplicate_ref import InvoiceDuplicateRef
    from ..models.invoice_e_invoice_details import InvoiceEInvoiceDetails
    from ..models.invoice_early_payment import InvoiceEarlyPayment
    from ..models.invoice_line_item import InvoiceLineItem
    from ..models.invoice_rejection import InvoiceRejection
    from ..models.invoice_replacement_check import InvoiceReplacementCheck
    from ..models.invoice_resolution_proposal import InvoiceResolutionProposal
    from ..models.invoice_source_document import InvoiceSourceDocument
    from ..models.late_fee_terms import LateFeeTerms
    from ..models.no_po_comparison import NoPoComparison
    from ..models.remittance_instructions import RemittanceInstructions
    from ..models.supplier_approval_view import SupplierApprovalView
    from ..models.supplier_bank_details_confirmation_view import (
        SupplierBankDetailsConfirmationView,
    )
    from ..models.supplier_held_back_view import SupplierHeldBackView
    from ..models.supplier_payment_problem_view import SupplierPaymentProblemView
    from ..models.supplier_remittance_view import SupplierRemittanceView
    from ..models.supplier_settlement_view import SupplierSettlementView
    from ..models.uncredited_original import UncreditedOriginal


T = TypeVar("T", bound="GetInvoiceResultSupplierInvoice")


@_attrs_define
class GetInvoiceResultSupplierInvoice:
    """
    Attributes:
        id (str):
        replacement (InvoiceReplacementCheck | Unset):
        uncredited_originals (list[UncreditedOriginal] | Unset):
        supplier (str | Unset):
        buyer_org_id (str | Unset):
        supplier_org_id (str | Unset):
        created_at (str | Unset):
        cloud_provider (GetInvoiceResultSupplierInvoiceCloudProvider | Unset):
        late_fee_terms (LateFeeTerms | Unset):
        amount (float | Unset):
        supplier_connection_id (str | Unset):
        currency (str | Unset):
        buyer_org_name (str | Unset):
        buyer_region_name (str | Unset):
        supplier_region_name (str | Unset):
        contract_id (str | Unset):
        line_items (list[InvoiceLineItem] | Unset):
        po (str | Unset):
        po_line_no (float | Unset):
        bills_no_po_line (bool | Unset):
        party_details (GetInvoiceResultSupplierInvoicePartyDetails | Unset):
        match_status (GetInvoiceResultSupplierInvoiceMatchStatus | Unset):
        no_po_comparison (NoPoComparison | Unset):
        payment_route (GetInvoiceResultSupplierInvoicePaymentRoute | Unset):
        paid (bool | Unset):
        due_in_days (float | Unset):
        due_date (str | Unset):
        paid_at (str | Unset):
        due_date_source (GetInvoiceResultSupplierInvoiceDueDateSource | Unset):
        early_payment (InvoiceEarlyPayment | Unset):
        contract_early_payment (InvoiceEarlyPayment | Unset):
        early_payment_credit_note_id (str | Unset):
        last_reminded_at (str | Unset):
        last_approver_reminded_at (str | Unset):
        rejection (InvoiceRejection | Unset):
        supplier_proposal (InvoiceResolutionProposal | Unset):
        replaces_invoice_id (str | Unset):
        replaces_invoice_ids (list[str] | Unset):
        replaced_by_invoice_ids (list[str] | Unset):
        possible_duplicates (list[InvoiceDuplicateRef] | Unset):
        duplicates_checked (bool | Unset):
        has_lookup_rows (bool | Unset):
        source (GetInvoiceResultSupplierInvoiceSource | Unset):
        entered_by (GetInvoiceResultSupplierInvoiceEnteredBy | Unset):
        invoice_date (str | Unset):
        submitted_format (GetInvoiceResultSupplierInvoiceSubmittedFormat | Unset):
        e_invoice (EInvoiceSummary | Unset):
        e_invoice_details (InvoiceEInvoiceDetails | Unset):
        e_invoice_buyer_downloaded_at (str | Unset):
        issued_in_billing_software (bool | Unset):
        external_invoice_number (str | Unset):
        adjustments (list[InvoiceAdjustment] | Unset):
        tax_amount (float | Unset):
        tax_breakdown (list[InvoiceBreakdownEntry] | Unset):
        withholdings (list[InvoiceBreakdownEntry] | Unset):
        document_type (GetInvoiceResultSupplierInvoiceDocumentType | Unset):
        amends_invoice_id (str | Unset):
        amends_external_invoice_number (str | Unset):
        debit_note_ids (list[str] | Unset):
        invoice_kind (GetInvoiceResultSupplierInvoiceInvoiceKind | Unset):
        deductions (list[InvoiceDeduction] | Unset):
        credit_applications (list[InvoiceCreditApplication] | Unset):
        credit_note_ids (list[str] | Unset):
        credit_version (float | Unset):
        payment_currency_amount (InvoiceCurrencyAmount | Unset):
        tax_currency_amount (InvoiceCurrencyAmount | Unset):
        remittance_instructions (RemittanceInstructions | Unset):
        bank_lane (str | Unset):
        source_document (InvoiceSourceDocument | Unset):
        has_original_pdf (bool | Unset):
        can_offer_early_payment (bool | Unset):
        held_back (SupplierHeldBackView | Unset):
        settlement (SupplierSettlementView | Unset):
        payment_problem (SupplierPaymentProblemView | Unset):
        bank_details_confirmation (SupplierBankDetailsConfirmationView | Unset):
        base_currency_amount (InvoiceBaseCurrencyAmount | Unset):
        approval (SupplierApprovalView | Unset):
        payment (GetInvoiceResultSupplierInvoicePaymentType0 | GetInvoiceResultSupplierInvoicePaymentType1 | Unset):
        withdrawn_payment (GetInvoiceResultSupplierInvoiceWithdrawnPaymentType0 |
            GetInvoiceResultSupplierInvoiceWithdrawnPaymentType1 | Unset):
        remittances (list[SupplierRemittanceView] | Unset):
        buyer_workspace_id (str | Unset):
        next_reminder_at (str | Unset):
    """

    id: str
    replacement: InvoiceReplacementCheck | Unset = UNSET
    uncredited_originals: list[UncreditedOriginal] | Unset = UNSET
    supplier: str | Unset = UNSET
    buyer_org_id: str | Unset = UNSET
    supplier_org_id: str | Unset = UNSET
    created_at: str | Unset = UNSET
    cloud_provider: GetInvoiceResultSupplierInvoiceCloudProvider | Unset = UNSET
    late_fee_terms: LateFeeTerms | Unset = UNSET
    amount: float | Unset = UNSET
    supplier_connection_id: str | Unset = UNSET
    currency: str | Unset = UNSET
    buyer_org_name: str | Unset = UNSET
    buyer_region_name: str | Unset = UNSET
    supplier_region_name: str | Unset = UNSET
    contract_id: str | Unset = UNSET
    line_items: list[InvoiceLineItem] | Unset = UNSET
    po: str | Unset = UNSET
    po_line_no: float | Unset = UNSET
    bills_no_po_line: bool | Unset = UNSET
    party_details: GetInvoiceResultSupplierInvoicePartyDetails | Unset = UNSET
    match_status: GetInvoiceResultSupplierInvoiceMatchStatus | Unset = UNSET
    no_po_comparison: NoPoComparison | Unset = UNSET
    payment_route: GetInvoiceResultSupplierInvoicePaymentRoute | Unset = UNSET
    paid: bool | Unset = UNSET
    due_in_days: float | Unset = UNSET
    due_date: str | Unset = UNSET
    paid_at: str | Unset = UNSET
    due_date_source: GetInvoiceResultSupplierInvoiceDueDateSource | Unset = UNSET
    early_payment: InvoiceEarlyPayment | Unset = UNSET
    contract_early_payment: InvoiceEarlyPayment | Unset = UNSET
    early_payment_credit_note_id: str | Unset = UNSET
    last_reminded_at: str | Unset = UNSET
    last_approver_reminded_at: str | Unset = UNSET
    rejection: InvoiceRejection | Unset = UNSET
    supplier_proposal: InvoiceResolutionProposal | Unset = UNSET
    replaces_invoice_id: str | Unset = UNSET
    replaces_invoice_ids: list[str] | Unset = UNSET
    replaced_by_invoice_ids: list[str] | Unset = UNSET
    possible_duplicates: list[InvoiceDuplicateRef] | Unset = UNSET
    duplicates_checked: bool | Unset = UNSET
    has_lookup_rows: bool | Unset = UNSET
    source: GetInvoiceResultSupplierInvoiceSource | Unset = UNSET
    entered_by: GetInvoiceResultSupplierInvoiceEnteredBy | Unset = UNSET
    invoice_date: str | Unset = UNSET
    submitted_format: GetInvoiceResultSupplierInvoiceSubmittedFormat | Unset = UNSET
    e_invoice: EInvoiceSummary | Unset = UNSET
    e_invoice_details: InvoiceEInvoiceDetails | Unset = UNSET
    e_invoice_buyer_downloaded_at: str | Unset = UNSET
    issued_in_billing_software: bool | Unset = UNSET
    external_invoice_number: str | Unset = UNSET
    adjustments: list[InvoiceAdjustment] | Unset = UNSET
    tax_amount: float | Unset = UNSET
    tax_breakdown: list[InvoiceBreakdownEntry] | Unset = UNSET
    withholdings: list[InvoiceBreakdownEntry] | Unset = UNSET
    document_type: GetInvoiceResultSupplierInvoiceDocumentType | Unset = UNSET
    amends_invoice_id: str | Unset = UNSET
    amends_external_invoice_number: str | Unset = UNSET
    debit_note_ids: list[str] | Unset = UNSET
    invoice_kind: GetInvoiceResultSupplierInvoiceInvoiceKind | Unset = UNSET
    deductions: list[InvoiceDeduction] | Unset = UNSET
    credit_applications: list[InvoiceCreditApplication] | Unset = UNSET
    credit_note_ids: list[str] | Unset = UNSET
    credit_version: float | Unset = UNSET
    payment_currency_amount: InvoiceCurrencyAmount | Unset = UNSET
    tax_currency_amount: InvoiceCurrencyAmount | Unset = UNSET
    remittance_instructions: RemittanceInstructions | Unset = UNSET
    bank_lane: str | Unset = UNSET
    source_document: InvoiceSourceDocument | Unset = UNSET
    has_original_pdf: bool | Unset = UNSET
    can_offer_early_payment: bool | Unset = UNSET
    held_back: SupplierHeldBackView | Unset = UNSET
    settlement: SupplierSettlementView | Unset = UNSET
    payment_problem: SupplierPaymentProblemView | Unset = UNSET
    bank_details_confirmation: SupplierBankDetailsConfirmationView | Unset = UNSET
    base_currency_amount: InvoiceBaseCurrencyAmount | Unset = UNSET
    approval: SupplierApprovalView | Unset = UNSET
    payment: (
        GetInvoiceResultSupplierInvoicePaymentType0
        | GetInvoiceResultSupplierInvoicePaymentType1
        | Unset
    ) = UNSET
    withdrawn_payment: (
        GetInvoiceResultSupplierInvoiceWithdrawnPaymentType0
        | GetInvoiceResultSupplierInvoiceWithdrawnPaymentType1
        | Unset
    ) = UNSET
    remittances: list[SupplierRemittanceView] | Unset = UNSET
    buyer_workspace_id: str | Unset = UNSET
    next_reminder_at: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        from ..models.get_invoice_result_supplier_invoice_payment_type_0 import (
            GetInvoiceResultSupplierInvoicePaymentType0,
        )
        from ..models.get_invoice_result_supplier_invoice_withdrawn_payment_type_0 import (
            GetInvoiceResultSupplierInvoiceWithdrawnPaymentType0,
        )

        id = self.id

        replacement: dict[str, Any] | Unset = UNSET
        if not isinstance(self.replacement, Unset):
            replacement = self.replacement.to_dict()

        uncredited_originals: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.uncredited_originals, Unset):
            uncredited_originals = []
            for uncredited_originals_item_data in self.uncredited_originals:
                uncredited_originals_item = uncredited_originals_item_data.to_dict()
                uncredited_originals.append(uncredited_originals_item)

        supplier = self.supplier

        buyer_org_id = self.buyer_org_id

        supplier_org_id = self.supplier_org_id

        created_at = self.created_at

        cloud_provider: str | Unset = UNSET
        if not isinstance(self.cloud_provider, Unset):
            cloud_provider = self.cloud_provider

        late_fee_terms: dict[str, Any] | Unset = UNSET
        if not isinstance(self.late_fee_terms, Unset):
            late_fee_terms = self.late_fee_terms.to_dict()

        amount = self.amount

        supplier_connection_id = self.supplier_connection_id

        currency = self.currency

        buyer_org_name = self.buyer_org_name

        buyer_region_name = self.buyer_region_name

        supplier_region_name = self.supplier_region_name

        contract_id = self.contract_id

        line_items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.line_items, Unset):
            line_items = []
            for line_items_item_data in self.line_items:
                line_items_item = line_items_item_data.to_dict()
                line_items.append(line_items_item)

        po = self.po

        po_line_no = self.po_line_no

        bills_no_po_line = self.bills_no_po_line

        party_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.party_details, Unset):
            party_details = self.party_details.to_dict()

        match_status: str | Unset = UNSET
        if not isinstance(self.match_status, Unset):
            match_status = self.match_status

        no_po_comparison: dict[str, Any] | Unset = UNSET
        if not isinstance(self.no_po_comparison, Unset):
            no_po_comparison = self.no_po_comparison.to_dict()

        payment_route: str | Unset = UNSET
        if not isinstance(self.payment_route, Unset):
            payment_route = self.payment_route

        paid = self.paid

        due_in_days = self.due_in_days

        due_date = self.due_date

        paid_at = self.paid_at

        due_date_source: str | Unset = UNSET
        if not isinstance(self.due_date_source, Unset):
            due_date_source = self.due_date_source

        early_payment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.early_payment, Unset):
            early_payment = self.early_payment.to_dict()

        contract_early_payment: dict[str, Any] | Unset = UNSET
        if not isinstance(self.contract_early_payment, Unset):
            contract_early_payment = self.contract_early_payment.to_dict()

        early_payment_credit_note_id = self.early_payment_credit_note_id

        last_reminded_at = self.last_reminded_at

        last_approver_reminded_at = self.last_approver_reminded_at

        rejection: dict[str, Any] | Unset = UNSET
        if not isinstance(self.rejection, Unset):
            rejection = self.rejection.to_dict()

        supplier_proposal: dict[str, Any] | Unset = UNSET
        if not isinstance(self.supplier_proposal, Unset):
            supplier_proposal = self.supplier_proposal.to_dict()

        replaces_invoice_id = self.replaces_invoice_id

        replaces_invoice_ids: list[str] | Unset = UNSET
        if not isinstance(self.replaces_invoice_ids, Unset):
            replaces_invoice_ids = self.replaces_invoice_ids

        replaced_by_invoice_ids: list[str] | Unset = UNSET
        if not isinstance(self.replaced_by_invoice_ids, Unset):
            replaced_by_invoice_ids = self.replaced_by_invoice_ids

        possible_duplicates: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.possible_duplicates, Unset):
            possible_duplicates = []
            for possible_duplicates_item_data in self.possible_duplicates:
                possible_duplicates_item = possible_duplicates_item_data.to_dict()
                possible_duplicates.append(possible_duplicates_item)

        duplicates_checked = self.duplicates_checked

        has_lookup_rows = self.has_lookup_rows

        source: str | Unset = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        entered_by: str | Unset = UNSET
        if not isinstance(self.entered_by, Unset):
            entered_by = self.entered_by

        invoice_date = self.invoice_date

        submitted_format: str | Unset = UNSET
        if not isinstance(self.submitted_format, Unset):
            submitted_format = self.submitted_format

        e_invoice: dict[str, Any] | Unset = UNSET
        if not isinstance(self.e_invoice, Unset):
            e_invoice = self.e_invoice.to_dict()

        e_invoice_details: dict[str, Any] | Unset = UNSET
        if not isinstance(self.e_invoice_details, Unset):
            e_invoice_details = self.e_invoice_details.to_dict()

        e_invoice_buyer_downloaded_at = self.e_invoice_buyer_downloaded_at

        issued_in_billing_software = self.issued_in_billing_software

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

        withholdings: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.withholdings, Unset):
            withholdings = []
            for withholdings_item_data in self.withholdings:
                withholdings_item = withholdings_item_data.to_dict()
                withholdings.append(withholdings_item)

        document_type: str | Unset = UNSET
        if not isinstance(self.document_type, Unset):
            document_type = self.document_type

        amends_invoice_id = self.amends_invoice_id

        amends_external_invoice_number = self.amends_external_invoice_number

        debit_note_ids: list[str] | Unset = UNSET
        if not isinstance(self.debit_note_ids, Unset):
            debit_note_ids = self.debit_note_ids

        invoice_kind: str | Unset = UNSET
        if not isinstance(self.invoice_kind, Unset):
            invoice_kind = self.invoice_kind

        deductions: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.deductions, Unset):
            deductions = []
            for deductions_item_data in self.deductions:
                deductions_item = deductions_item_data.to_dict()
                deductions.append(deductions_item)

        credit_applications: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.credit_applications, Unset):
            credit_applications = []
            for credit_applications_item_data in self.credit_applications:
                credit_applications_item = credit_applications_item_data.to_dict()
                credit_applications.append(credit_applications_item)

        credit_note_ids: list[str] | Unset = UNSET
        if not isinstance(self.credit_note_ids, Unset):
            credit_note_ids = self.credit_note_ids

        credit_version = self.credit_version

        payment_currency_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_currency_amount, Unset):
            payment_currency_amount = self.payment_currency_amount.to_dict()

        tax_currency_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.tax_currency_amount, Unset):
            tax_currency_amount = self.tax_currency_amount.to_dict()

        remittance_instructions: dict[str, Any] | Unset = UNSET
        if not isinstance(self.remittance_instructions, Unset):
            remittance_instructions = self.remittance_instructions.to_dict()

        bank_lane = self.bank_lane

        source_document: dict[str, Any] | Unset = UNSET
        if not isinstance(self.source_document, Unset):
            source_document = self.source_document.to_dict()

        has_original_pdf = self.has_original_pdf

        can_offer_early_payment = self.can_offer_early_payment

        held_back: dict[str, Any] | Unset = UNSET
        if not isinstance(self.held_back, Unset):
            held_back = self.held_back.to_dict()

        settlement: dict[str, Any] | Unset = UNSET
        if not isinstance(self.settlement, Unset):
            settlement = self.settlement.to_dict()

        payment_problem: dict[str, Any] | Unset = UNSET
        if not isinstance(self.payment_problem, Unset):
            payment_problem = self.payment_problem.to_dict()

        bank_details_confirmation: dict[str, Any] | Unset = UNSET
        if not isinstance(self.bank_details_confirmation, Unset):
            bank_details_confirmation = self.bank_details_confirmation.to_dict()

        base_currency_amount: dict[str, Any] | Unset = UNSET
        if not isinstance(self.base_currency_amount, Unset):
            base_currency_amount = self.base_currency_amount.to_dict()

        approval: dict[str, Any] | Unset = UNSET
        if not isinstance(self.approval, Unset):
            approval = self.approval.to_dict()

        payment: dict[str, Any] | Unset
        if isinstance(self.payment, Unset):
            payment = UNSET
        elif isinstance(self.payment, GetInvoiceResultSupplierInvoicePaymentType0):
            payment = self.payment.to_dict()
        else:
            payment = self.payment.to_dict()

        withdrawn_payment: dict[str, Any] | Unset
        if isinstance(self.withdrawn_payment, Unset):
            withdrawn_payment = UNSET
        elif isinstance(
            self.withdrawn_payment, GetInvoiceResultSupplierInvoiceWithdrawnPaymentType0
        ):
            withdrawn_payment = self.withdrawn_payment.to_dict()
        else:
            withdrawn_payment = self.withdrawn_payment.to_dict()

        remittances: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.remittances, Unset):
            remittances = []
            for remittances_item_data in self.remittances:
                remittances_item = remittances_item_data.to_dict()
                remittances.append(remittances_item)

        buyer_workspace_id = self.buyer_workspace_id

        next_reminder_at = self.next_reminder_at

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if replacement is not UNSET:
            field_dict["replacement"] = replacement
        if uncredited_originals is not UNSET:
            field_dict["uncreditedOriginals"] = uncredited_originals
        if supplier is not UNSET:
            field_dict["supplier"] = supplier
        if buyer_org_id is not UNSET:
            field_dict["buyerOrgId"] = buyer_org_id
        if supplier_org_id is not UNSET:
            field_dict["supplierOrgId"] = supplier_org_id
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if cloud_provider is not UNSET:
            field_dict["cloudProvider"] = cloud_provider
        if late_fee_terms is not UNSET:
            field_dict["lateFeeTerms"] = late_fee_terms
        if amount is not UNSET:
            field_dict["amount"] = amount
        if supplier_connection_id is not UNSET:
            field_dict["supplierConnectionId"] = supplier_connection_id
        if currency is not UNSET:
            field_dict["currency"] = currency
        if buyer_org_name is not UNSET:
            field_dict["buyerOrgName"] = buyer_org_name
        if buyer_region_name is not UNSET:
            field_dict["buyerRegionName"] = buyer_region_name
        if supplier_region_name is not UNSET:
            field_dict["supplierRegionName"] = supplier_region_name
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if line_items is not UNSET:
            field_dict["lineItems"] = line_items
        if po is not UNSET:
            field_dict["po"] = po
        if po_line_no is not UNSET:
            field_dict["poLineNo"] = po_line_no
        if bills_no_po_line is not UNSET:
            field_dict["billsNoPoLine"] = bills_no_po_line
        if party_details is not UNSET:
            field_dict["partyDetails"] = party_details
        if match_status is not UNSET:
            field_dict["matchStatus"] = match_status
        if no_po_comparison is not UNSET:
            field_dict["noPoComparison"] = no_po_comparison
        if payment_route is not UNSET:
            field_dict["paymentRoute"] = payment_route
        if paid is not UNSET:
            field_dict["paid"] = paid
        if due_in_days is not UNSET:
            field_dict["dueInDays"] = due_in_days
        if due_date is not UNSET:
            field_dict["dueDate"] = due_date
        if paid_at is not UNSET:
            field_dict["paidAt"] = paid_at
        if due_date_source is not UNSET:
            field_dict["dueDateSource"] = due_date_source
        if early_payment is not UNSET:
            field_dict["earlyPayment"] = early_payment
        if contract_early_payment is not UNSET:
            field_dict["contractEarlyPayment"] = contract_early_payment
        if early_payment_credit_note_id is not UNSET:
            field_dict["earlyPaymentCreditNoteId"] = early_payment_credit_note_id
        if last_reminded_at is not UNSET:
            field_dict["lastRemindedAt"] = last_reminded_at
        if last_approver_reminded_at is not UNSET:
            field_dict["lastApproverRemindedAt"] = last_approver_reminded_at
        if rejection is not UNSET:
            field_dict["rejection"] = rejection
        if supplier_proposal is not UNSET:
            field_dict["supplierProposal"] = supplier_proposal
        if replaces_invoice_id is not UNSET:
            field_dict["replacesInvoiceId"] = replaces_invoice_id
        if replaces_invoice_ids is not UNSET:
            field_dict["replacesInvoiceIds"] = replaces_invoice_ids
        if replaced_by_invoice_ids is not UNSET:
            field_dict["replacedByInvoiceIds"] = replaced_by_invoice_ids
        if possible_duplicates is not UNSET:
            field_dict["possibleDuplicates"] = possible_duplicates
        if duplicates_checked is not UNSET:
            field_dict["duplicatesChecked"] = duplicates_checked
        if has_lookup_rows is not UNSET:
            field_dict["hasLookupRows"] = has_lookup_rows
        if source is not UNSET:
            field_dict["source"] = source
        if entered_by is not UNSET:
            field_dict["enteredBy"] = entered_by
        if invoice_date is not UNSET:
            field_dict["invoiceDate"] = invoice_date
        if submitted_format is not UNSET:
            field_dict["submittedFormat"] = submitted_format
        if e_invoice is not UNSET:
            field_dict["eInvoice"] = e_invoice
        if e_invoice_details is not UNSET:
            field_dict["eInvoiceDetails"] = e_invoice_details
        if e_invoice_buyer_downloaded_at is not UNSET:
            field_dict["eInvoiceBuyerDownloadedAt"] = e_invoice_buyer_downloaded_at
        if issued_in_billing_software is not UNSET:
            field_dict["issuedInBillingSoftware"] = issued_in_billing_software
        if external_invoice_number is not UNSET:
            field_dict["externalInvoiceNumber"] = external_invoice_number
        if adjustments is not UNSET:
            field_dict["adjustments"] = adjustments
        if tax_amount is not UNSET:
            field_dict["taxAmount"] = tax_amount
        if tax_breakdown is not UNSET:
            field_dict["taxBreakdown"] = tax_breakdown
        if withholdings is not UNSET:
            field_dict["withholdings"] = withholdings
        if document_type is not UNSET:
            field_dict["documentType"] = document_type
        if amends_invoice_id is not UNSET:
            field_dict["amendsInvoiceId"] = amends_invoice_id
        if amends_external_invoice_number is not UNSET:
            field_dict["amendsExternalInvoiceNumber"] = amends_external_invoice_number
        if debit_note_ids is not UNSET:
            field_dict["debitNoteIds"] = debit_note_ids
        if invoice_kind is not UNSET:
            field_dict["invoiceKind"] = invoice_kind
        if deductions is not UNSET:
            field_dict["deductions"] = deductions
        if credit_applications is not UNSET:
            field_dict["creditApplications"] = credit_applications
        if credit_note_ids is not UNSET:
            field_dict["creditNoteIds"] = credit_note_ids
        if credit_version is not UNSET:
            field_dict["creditVersion"] = credit_version
        if payment_currency_amount is not UNSET:
            field_dict["paymentCurrencyAmount"] = payment_currency_amount
        if tax_currency_amount is not UNSET:
            field_dict["taxCurrencyAmount"] = tax_currency_amount
        if remittance_instructions is not UNSET:
            field_dict["remittanceInstructions"] = remittance_instructions
        if bank_lane is not UNSET:
            field_dict["bankLane"] = bank_lane
        if source_document is not UNSET:
            field_dict["sourceDocument"] = source_document
        if has_original_pdf is not UNSET:
            field_dict["hasOriginalPdf"] = has_original_pdf
        if can_offer_early_payment is not UNSET:
            field_dict["canOfferEarlyPayment"] = can_offer_early_payment
        if held_back is not UNSET:
            field_dict["heldBack"] = held_back
        if settlement is not UNSET:
            field_dict["settlement"] = settlement
        if payment_problem is not UNSET:
            field_dict["paymentProblem"] = payment_problem
        if bank_details_confirmation is not UNSET:
            field_dict["bankDetailsConfirmation"] = bank_details_confirmation
        if base_currency_amount is not UNSET:
            field_dict["baseCurrencyAmount"] = base_currency_amount
        if approval is not UNSET:
            field_dict["approval"] = approval
        if payment is not UNSET:
            field_dict["payment"] = payment
        if withdrawn_payment is not UNSET:
            field_dict["withdrawnPayment"] = withdrawn_payment
        if remittances is not UNSET:
            field_dict["remittances"] = remittances
        if buyer_workspace_id is not UNSET:
            field_dict["buyerWorkspaceId"] = buyer_workspace_id
        if next_reminder_at is not UNSET:
            field_dict["nextReminderAt"] = next_reminder_at

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.e_invoice_summary import EInvoiceSummary
        from ..models.get_invoice_result_supplier_invoice_party_details import (
            GetInvoiceResultSupplierInvoicePartyDetails,
        )
        from ..models.get_invoice_result_supplier_invoice_payment_type_0 import (
            GetInvoiceResultSupplierInvoicePaymentType0,
        )
        from ..models.get_invoice_result_supplier_invoice_payment_type_1 import (
            GetInvoiceResultSupplierInvoicePaymentType1,
        )
        from ..models.get_invoice_result_supplier_invoice_withdrawn_payment_type_0 import (
            GetInvoiceResultSupplierInvoiceWithdrawnPaymentType0,
        )
        from ..models.get_invoice_result_supplier_invoice_withdrawn_payment_type_1 import (
            GetInvoiceResultSupplierInvoiceWithdrawnPaymentType1,
        )
        from ..models.invoice_adjustment import InvoiceAdjustment
        from ..models.invoice_base_currency_amount import InvoiceBaseCurrencyAmount
        from ..models.invoice_breakdown_entry import InvoiceBreakdownEntry
        from ..models.invoice_credit_application import InvoiceCreditApplication
        from ..models.invoice_currency_amount import InvoiceCurrencyAmount
        from ..models.invoice_deduction import InvoiceDeduction
        from ..models.invoice_duplicate_ref import InvoiceDuplicateRef
        from ..models.invoice_e_invoice_details import InvoiceEInvoiceDetails
        from ..models.invoice_early_payment import InvoiceEarlyPayment
        from ..models.invoice_line_item import InvoiceLineItem
        from ..models.invoice_rejection import InvoiceRejection
        from ..models.invoice_replacement_check import InvoiceReplacementCheck
        from ..models.invoice_resolution_proposal import InvoiceResolutionProposal
        from ..models.invoice_source_document import InvoiceSourceDocument
        from ..models.late_fee_terms import LateFeeTerms
        from ..models.no_po_comparison import NoPoComparison
        from ..models.remittance_instructions import RemittanceInstructions
        from ..models.supplier_approval_view import SupplierApprovalView
        from ..models.supplier_bank_details_confirmation_view import (
            SupplierBankDetailsConfirmationView,
        )
        from ..models.supplier_held_back_view import SupplierHeldBackView
        from ..models.supplier_payment_problem_view import SupplierPaymentProblemView
        from ..models.supplier_remittance_view import SupplierRemittanceView
        from ..models.supplier_settlement_view import SupplierSettlementView
        from ..models.uncredited_original import UncreditedOriginal

        d = dict(src_dict)
        id = d.pop("id")

        _replacement = d.pop("replacement", UNSET)
        replacement: InvoiceReplacementCheck | Unset
        if isinstance(_replacement, Unset):
            replacement = UNSET
        else:
            replacement = InvoiceReplacementCheck.from_dict(_replacement)

        _uncredited_originals = d.pop("uncreditedOriginals", UNSET)
        uncredited_originals: list[UncreditedOriginal] | Unset = UNSET
        if _uncredited_originals is not UNSET:
            uncredited_originals = []
            for uncredited_originals_item_data in _uncredited_originals:
                uncredited_originals_item = UncreditedOriginal.from_dict(
                    uncredited_originals_item_data
                )

                uncredited_originals.append(uncredited_originals_item)

        supplier = d.pop("supplier", UNSET)

        buyer_org_id = d.pop("buyerOrgId", UNSET)

        supplier_org_id = d.pop("supplierOrgId", UNSET)

        created_at = d.pop("createdAt", UNSET)

        _cloud_provider = d.pop("cloudProvider", UNSET)
        cloud_provider: GetInvoiceResultSupplierInvoiceCloudProvider | Unset
        if isinstance(_cloud_provider, Unset):
            cloud_provider = UNSET
        else:
            cloud_provider = check_get_invoice_result_supplier_invoice_cloud_provider(
                _cloud_provider
            )

        _late_fee_terms = d.pop("lateFeeTerms", UNSET)
        late_fee_terms: LateFeeTerms | Unset
        if isinstance(_late_fee_terms, Unset):
            late_fee_terms = UNSET
        else:
            late_fee_terms = LateFeeTerms.from_dict(_late_fee_terms)

        amount = d.pop("amount", UNSET)

        supplier_connection_id = d.pop("supplierConnectionId", UNSET)

        currency = d.pop("currency", UNSET)

        buyer_org_name = d.pop("buyerOrgName", UNSET)

        buyer_region_name = d.pop("buyerRegionName", UNSET)

        supplier_region_name = d.pop("supplierRegionName", UNSET)

        contract_id = d.pop("contractId", UNSET)

        _line_items = d.pop("lineItems", UNSET)
        line_items: list[InvoiceLineItem] | Unset = UNSET
        if _line_items is not UNSET:
            line_items = []
            for line_items_item_data in _line_items:
                line_items_item = InvoiceLineItem.from_dict(line_items_item_data)

                line_items.append(line_items_item)

        po = d.pop("po", UNSET)

        po_line_no = d.pop("poLineNo", UNSET)

        bills_no_po_line = d.pop("billsNoPoLine", UNSET)

        _party_details = d.pop("partyDetails", UNSET)
        party_details: GetInvoiceResultSupplierInvoicePartyDetails | Unset
        if isinstance(_party_details, Unset):
            party_details = UNSET
        else:
            party_details = GetInvoiceResultSupplierInvoicePartyDetails.from_dict(
                _party_details
            )

        _match_status = d.pop("matchStatus", UNSET)
        match_status: GetInvoiceResultSupplierInvoiceMatchStatus | Unset
        if isinstance(_match_status, Unset):
            match_status = UNSET
        else:
            match_status = check_get_invoice_result_supplier_invoice_match_status(
                _match_status
            )

        _no_po_comparison = d.pop("noPoComparison", UNSET)
        no_po_comparison: NoPoComparison | Unset
        if isinstance(_no_po_comparison, Unset):
            no_po_comparison = UNSET
        else:
            no_po_comparison = NoPoComparison.from_dict(_no_po_comparison)

        _payment_route = d.pop("paymentRoute", UNSET)
        payment_route: GetInvoiceResultSupplierInvoicePaymentRoute | Unset
        if isinstance(_payment_route, Unset):
            payment_route = UNSET
        else:
            payment_route = check_get_invoice_result_supplier_invoice_payment_route(
                _payment_route
            )

        paid = d.pop("paid", UNSET)

        due_in_days = d.pop("dueInDays", UNSET)

        due_date = d.pop("dueDate", UNSET)

        paid_at = d.pop("paidAt", UNSET)

        _due_date_source = d.pop("dueDateSource", UNSET)
        due_date_source: GetInvoiceResultSupplierInvoiceDueDateSource | Unset
        if isinstance(_due_date_source, Unset):
            due_date_source = UNSET
        else:
            due_date_source = check_get_invoice_result_supplier_invoice_due_date_source(
                _due_date_source
            )

        _early_payment = d.pop("earlyPayment", UNSET)
        early_payment: InvoiceEarlyPayment | Unset
        if isinstance(_early_payment, Unset):
            early_payment = UNSET
        else:
            early_payment = InvoiceEarlyPayment.from_dict(_early_payment)

        _contract_early_payment = d.pop("contractEarlyPayment", UNSET)
        contract_early_payment: InvoiceEarlyPayment | Unset
        if isinstance(_contract_early_payment, Unset):
            contract_early_payment = UNSET
        else:
            contract_early_payment = InvoiceEarlyPayment.from_dict(
                _contract_early_payment
            )

        early_payment_credit_note_id = d.pop("earlyPaymentCreditNoteId", UNSET)

        last_reminded_at = d.pop("lastRemindedAt", UNSET)

        last_approver_reminded_at = d.pop("lastApproverRemindedAt", UNSET)

        _rejection = d.pop("rejection", UNSET)
        rejection: InvoiceRejection | Unset
        if isinstance(_rejection, Unset):
            rejection = UNSET
        else:
            rejection = InvoiceRejection.from_dict(_rejection)

        _supplier_proposal = d.pop("supplierProposal", UNSET)
        supplier_proposal: InvoiceResolutionProposal | Unset
        if isinstance(_supplier_proposal, Unset):
            supplier_proposal = UNSET
        else:
            supplier_proposal = InvoiceResolutionProposal.from_dict(_supplier_proposal)

        replaces_invoice_id = d.pop("replacesInvoiceId", UNSET)

        replaces_invoice_ids = cast(list[str], d.pop("replacesInvoiceIds", UNSET))

        replaced_by_invoice_ids = cast(list[str], d.pop("replacedByInvoiceIds", UNSET))

        _possible_duplicates = d.pop("possibleDuplicates", UNSET)
        possible_duplicates: list[InvoiceDuplicateRef] | Unset = UNSET
        if _possible_duplicates is not UNSET:
            possible_duplicates = []
            for possible_duplicates_item_data in _possible_duplicates:
                possible_duplicates_item = InvoiceDuplicateRef.from_dict(
                    possible_duplicates_item_data
                )

                possible_duplicates.append(possible_duplicates_item)

        duplicates_checked = d.pop("duplicatesChecked", UNSET)

        has_lookup_rows = d.pop("hasLookupRows", UNSET)

        _source = d.pop("source", UNSET)
        source: GetInvoiceResultSupplierInvoiceSource | Unset
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_get_invoice_result_supplier_invoice_source(_source)

        _entered_by = d.pop("enteredBy", UNSET)
        entered_by: GetInvoiceResultSupplierInvoiceEnteredBy | Unset
        if isinstance(_entered_by, Unset):
            entered_by = UNSET
        else:
            entered_by = check_get_invoice_result_supplier_invoice_entered_by(
                _entered_by
            )

        invoice_date = d.pop("invoiceDate", UNSET)

        _submitted_format = d.pop("submittedFormat", UNSET)
        submitted_format: GetInvoiceResultSupplierInvoiceSubmittedFormat | Unset
        if isinstance(_submitted_format, Unset):
            submitted_format = UNSET
        else:
            submitted_format = (
                check_get_invoice_result_supplier_invoice_submitted_format(
                    _submitted_format
                )
            )

        _e_invoice = d.pop("eInvoice", UNSET)
        e_invoice: EInvoiceSummary | Unset
        if isinstance(_e_invoice, Unset):
            e_invoice = UNSET
        else:
            e_invoice = EInvoiceSummary.from_dict(_e_invoice)

        _e_invoice_details = d.pop("eInvoiceDetails", UNSET)
        e_invoice_details: InvoiceEInvoiceDetails | Unset
        if isinstance(_e_invoice_details, Unset):
            e_invoice_details = UNSET
        else:
            e_invoice_details = InvoiceEInvoiceDetails.from_dict(_e_invoice_details)

        e_invoice_buyer_downloaded_at = d.pop("eInvoiceBuyerDownloadedAt", UNSET)

        issued_in_billing_software = d.pop("issuedInBillingSoftware", UNSET)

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

        _withholdings = d.pop("withholdings", UNSET)
        withholdings: list[InvoiceBreakdownEntry] | Unset = UNSET
        if _withholdings is not UNSET:
            withholdings = []
            for withholdings_item_data in _withholdings:
                withholdings_item = InvoiceBreakdownEntry.from_dict(
                    withholdings_item_data
                )

                withholdings.append(withholdings_item)

        _document_type = d.pop("documentType", UNSET)
        document_type: GetInvoiceResultSupplierInvoiceDocumentType | Unset
        if isinstance(_document_type, Unset):
            document_type = UNSET
        else:
            document_type = check_get_invoice_result_supplier_invoice_document_type(
                _document_type
            )

        amends_invoice_id = d.pop("amendsInvoiceId", UNSET)

        amends_external_invoice_number = d.pop("amendsExternalInvoiceNumber", UNSET)

        debit_note_ids = cast(list[str], d.pop("debitNoteIds", UNSET))

        _invoice_kind = d.pop("invoiceKind", UNSET)
        invoice_kind: GetInvoiceResultSupplierInvoiceInvoiceKind | Unset
        if isinstance(_invoice_kind, Unset):
            invoice_kind = UNSET
        else:
            invoice_kind = check_get_invoice_result_supplier_invoice_invoice_kind(
                _invoice_kind
            )

        _deductions = d.pop("deductions", UNSET)
        deductions: list[InvoiceDeduction] | Unset = UNSET
        if _deductions is not UNSET:
            deductions = []
            for deductions_item_data in _deductions:
                deductions_item = InvoiceDeduction.from_dict(deductions_item_data)

                deductions.append(deductions_item)

        _credit_applications = d.pop("creditApplications", UNSET)
        credit_applications: list[InvoiceCreditApplication] | Unset = UNSET
        if _credit_applications is not UNSET:
            credit_applications = []
            for credit_applications_item_data in _credit_applications:
                credit_applications_item = InvoiceCreditApplication.from_dict(
                    credit_applications_item_data
                )

                credit_applications.append(credit_applications_item)

        credit_note_ids = cast(list[str], d.pop("creditNoteIds", UNSET))

        credit_version = d.pop("creditVersion", UNSET)

        _payment_currency_amount = d.pop("paymentCurrencyAmount", UNSET)
        payment_currency_amount: InvoiceCurrencyAmount | Unset
        if isinstance(_payment_currency_amount, Unset):
            payment_currency_amount = UNSET
        else:
            payment_currency_amount = InvoiceCurrencyAmount.from_dict(
                _payment_currency_amount
            )

        _tax_currency_amount = d.pop("taxCurrencyAmount", UNSET)
        tax_currency_amount: InvoiceCurrencyAmount | Unset
        if isinstance(_tax_currency_amount, Unset):
            tax_currency_amount = UNSET
        else:
            tax_currency_amount = InvoiceCurrencyAmount.from_dict(_tax_currency_amount)

        _remittance_instructions = d.pop("remittanceInstructions", UNSET)
        remittance_instructions: RemittanceInstructions | Unset
        if isinstance(_remittance_instructions, Unset):
            remittance_instructions = UNSET
        else:
            remittance_instructions = RemittanceInstructions.from_dict(
                _remittance_instructions
            )

        bank_lane = d.pop("bankLane", UNSET)

        _source_document = d.pop("sourceDocument", UNSET)
        source_document: InvoiceSourceDocument | Unset
        if isinstance(_source_document, Unset):
            source_document = UNSET
        else:
            source_document = InvoiceSourceDocument.from_dict(_source_document)

        has_original_pdf = d.pop("hasOriginalPdf", UNSET)

        can_offer_early_payment = d.pop("canOfferEarlyPayment", UNSET)

        _held_back = d.pop("heldBack", UNSET)
        held_back: SupplierHeldBackView | Unset
        if isinstance(_held_back, Unset):
            held_back = UNSET
        else:
            held_back = SupplierHeldBackView.from_dict(_held_back)

        _settlement = d.pop("settlement", UNSET)
        settlement: SupplierSettlementView | Unset
        if isinstance(_settlement, Unset):
            settlement = UNSET
        else:
            settlement = SupplierSettlementView.from_dict(_settlement)

        _payment_problem = d.pop("paymentProblem", UNSET)
        payment_problem: SupplierPaymentProblemView | Unset
        if isinstance(_payment_problem, Unset):
            payment_problem = UNSET
        else:
            payment_problem = SupplierPaymentProblemView.from_dict(_payment_problem)

        _bank_details_confirmation = d.pop("bankDetailsConfirmation", UNSET)
        bank_details_confirmation: SupplierBankDetailsConfirmationView | Unset
        if isinstance(_bank_details_confirmation, Unset):
            bank_details_confirmation = UNSET
        else:
            bank_details_confirmation = SupplierBankDetailsConfirmationView.from_dict(
                _bank_details_confirmation
            )

        _base_currency_amount = d.pop("baseCurrencyAmount", UNSET)
        base_currency_amount: InvoiceBaseCurrencyAmount | Unset
        if isinstance(_base_currency_amount, Unset):
            base_currency_amount = UNSET
        else:
            base_currency_amount = InvoiceBaseCurrencyAmount.from_dict(
                _base_currency_amount
            )

        _approval = d.pop("approval", UNSET)
        approval: SupplierApprovalView | Unset
        if isinstance(_approval, Unset):
            approval = UNSET
        else:
            approval = SupplierApprovalView.from_dict(_approval)

        def _parse_payment(
            data: object,
        ) -> (
            GetInvoiceResultSupplierInvoicePaymentType0
            | GetInvoiceResultSupplierInvoicePaymentType1
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                payment_type_0 = GetInvoiceResultSupplierInvoicePaymentType0.from_dict(
                    data
                )

                return payment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            payment_type_1 = GetInvoiceResultSupplierInvoicePaymentType1.from_dict(data)

            return payment_type_1

        payment = _parse_payment(d.pop("payment", UNSET))

        def _parse_withdrawn_payment(
            data: object,
        ) -> (
            GetInvoiceResultSupplierInvoiceWithdrawnPaymentType0
            | GetInvoiceResultSupplierInvoiceWithdrawnPaymentType1
            | Unset
        ):
            if isinstance(data, Unset):
                return data
            try:
                if not isinstance(data, dict):
                    raise TypeError()
                withdrawn_payment_type_0 = (
                    GetInvoiceResultSupplierInvoiceWithdrawnPaymentType0.from_dict(data)
                )

                return withdrawn_payment_type_0
            except (TypeError, ValueError, AttributeError, KeyError):
                pass
            if not isinstance(data, dict):
                raise TypeError()
            withdrawn_payment_type_1 = (
                GetInvoiceResultSupplierInvoiceWithdrawnPaymentType1.from_dict(data)
            )

            return withdrawn_payment_type_1

        withdrawn_payment = _parse_withdrawn_payment(d.pop("withdrawnPayment", UNSET))

        _remittances = d.pop("remittances", UNSET)
        remittances: list[SupplierRemittanceView] | Unset = UNSET
        if _remittances is not UNSET:
            remittances = []
            for remittances_item_data in _remittances:
                remittances_item = SupplierRemittanceView.from_dict(
                    remittances_item_data
                )

                remittances.append(remittances_item)

        buyer_workspace_id = d.pop("buyerWorkspaceId", UNSET)

        next_reminder_at = d.pop("nextReminderAt", UNSET)

        get_invoice_result_supplier_invoice = cls(
            id=id,
            replacement=replacement,
            uncredited_originals=uncredited_originals,
            supplier=supplier,
            buyer_org_id=buyer_org_id,
            supplier_org_id=supplier_org_id,
            created_at=created_at,
            cloud_provider=cloud_provider,
            late_fee_terms=late_fee_terms,
            amount=amount,
            supplier_connection_id=supplier_connection_id,
            currency=currency,
            buyer_org_name=buyer_org_name,
            buyer_region_name=buyer_region_name,
            supplier_region_name=supplier_region_name,
            contract_id=contract_id,
            line_items=line_items,
            po=po,
            po_line_no=po_line_no,
            bills_no_po_line=bills_no_po_line,
            party_details=party_details,
            match_status=match_status,
            no_po_comparison=no_po_comparison,
            payment_route=payment_route,
            paid=paid,
            due_in_days=due_in_days,
            due_date=due_date,
            paid_at=paid_at,
            due_date_source=due_date_source,
            early_payment=early_payment,
            contract_early_payment=contract_early_payment,
            early_payment_credit_note_id=early_payment_credit_note_id,
            last_reminded_at=last_reminded_at,
            last_approver_reminded_at=last_approver_reminded_at,
            rejection=rejection,
            supplier_proposal=supplier_proposal,
            replaces_invoice_id=replaces_invoice_id,
            replaces_invoice_ids=replaces_invoice_ids,
            replaced_by_invoice_ids=replaced_by_invoice_ids,
            possible_duplicates=possible_duplicates,
            duplicates_checked=duplicates_checked,
            has_lookup_rows=has_lookup_rows,
            source=source,
            entered_by=entered_by,
            invoice_date=invoice_date,
            submitted_format=submitted_format,
            e_invoice=e_invoice,
            e_invoice_details=e_invoice_details,
            e_invoice_buyer_downloaded_at=e_invoice_buyer_downloaded_at,
            issued_in_billing_software=issued_in_billing_software,
            external_invoice_number=external_invoice_number,
            adjustments=adjustments,
            tax_amount=tax_amount,
            tax_breakdown=tax_breakdown,
            withholdings=withholdings,
            document_type=document_type,
            amends_invoice_id=amends_invoice_id,
            amends_external_invoice_number=amends_external_invoice_number,
            debit_note_ids=debit_note_ids,
            invoice_kind=invoice_kind,
            deductions=deductions,
            credit_applications=credit_applications,
            credit_note_ids=credit_note_ids,
            credit_version=credit_version,
            payment_currency_amount=payment_currency_amount,
            tax_currency_amount=tax_currency_amount,
            remittance_instructions=remittance_instructions,
            bank_lane=bank_lane,
            source_document=source_document,
            has_original_pdf=has_original_pdf,
            can_offer_early_payment=can_offer_early_payment,
            held_back=held_back,
            settlement=settlement,
            payment_problem=payment_problem,
            bank_details_confirmation=bank_details_confirmation,
            base_currency_amount=base_currency_amount,
            approval=approval,
            payment=payment,
            withdrawn_payment=withdrawn_payment,
            remittances=remittances,
            buyer_workspace_id=buyer_workspace_id,
            next_reminder_at=next_reminder_at,
        )

        get_invoice_result_supplier_invoice.additional_properties = d
        return get_invoice_result_supplier_invoice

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
