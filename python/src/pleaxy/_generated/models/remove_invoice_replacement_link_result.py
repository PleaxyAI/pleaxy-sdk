from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.remove_invoice_replacement_link_result_cloud_provider import (
    RemoveInvoiceReplacementLinkResultCloudProvider,
    check_remove_invoice_replacement_link_result_cloud_provider,
)
from ..models.remove_invoice_replacement_link_result_discrepancy_reason import (
    RemoveInvoiceReplacementLinkResultDiscrepancyReason,
    check_remove_invoice_replacement_link_result_discrepancy_reason,
)
from ..models.remove_invoice_replacement_link_result_document_type import (
    RemoveInvoiceReplacementLinkResultDocumentType,
    check_remove_invoice_replacement_link_result_document_type,
)
from ..models.remove_invoice_replacement_link_result_due_date_source import (
    RemoveInvoiceReplacementLinkResultDueDateSource,
    check_remove_invoice_replacement_link_result_due_date_source,
)
from ..models.remove_invoice_replacement_link_result_entered_by import (
    RemoveInvoiceReplacementLinkResultEnteredBy,
    check_remove_invoice_replacement_link_result_entered_by,
)
from ..models.remove_invoice_replacement_link_result_invoice_kind import (
    RemoveInvoiceReplacementLinkResultInvoiceKind,
    check_remove_invoice_replacement_link_result_invoice_kind,
)
from ..models.remove_invoice_replacement_link_result_match_basis import (
    RemoveInvoiceReplacementLinkResultMatchBasis,
    check_remove_invoice_replacement_link_result_match_basis,
)
from ..models.remove_invoice_replacement_link_result_match_status import (
    RemoveInvoiceReplacementLinkResultMatchStatus,
    check_remove_invoice_replacement_link_result_match_status,
)
from ..models.remove_invoice_replacement_link_result_match_type import (
    RemoveInvoiceReplacementLinkResultMatchType,
    check_remove_invoice_replacement_link_result_match_type,
)
from ..models.remove_invoice_replacement_link_result_payment_route import (
    RemoveInvoiceReplacementLinkResultPaymentRoute,
    check_remove_invoice_replacement_link_result_payment_route,
)
from ..models.remove_invoice_replacement_link_result_source import (
    RemoveInvoiceReplacementLinkResultSource,
    check_remove_invoice_replacement_link_result_source,
)
from ..models.remove_invoice_replacement_link_result_submitted_format import (
    RemoveInvoiceReplacementLinkResultSubmittedFormat,
    check_remove_invoice_replacement_link_result_submitted_format,
)
from ..models.remove_invoice_replacement_link_result_unverified_reason import (
    RemoveInvoiceReplacementLinkResultUnverifiedReason,
    check_remove_invoice_replacement_link_result_unverified_reason,
)
from ..models.remove_invoice_replacement_link_result_usage_source import (
    RemoveInvoiceReplacementLinkResultUsageSource,
    check_remove_invoice_replacement_link_result_usage_source,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.approval_chain import ApprovalChain
    from ..models.bank_details_confirmation import BankDetailsConfirmation
    from ..models.e_invoice_summary import EInvoiceSummary
    from ..models.invoice_adjustment import InvoiceAdjustment
    from ..models.invoice_base_currency_amount import InvoiceBaseCurrencyAmount
    from ..models.invoice_breakdown_entry import InvoiceBreakdownEntry
    from ..models.invoice_control_finding import InvoiceControlFinding
    from ..models.invoice_credit_application import InvoiceCreditApplication
    from ..models.invoice_currency_amount import InvoiceCurrencyAmount
    from ..models.invoice_deduction import InvoiceDeduction
    from ..models.invoice_duplicate_ref import InvoiceDuplicateRef
    from ..models.invoice_e_invoice_details import InvoiceEInvoiceDetails
    from ..models.invoice_early_payment import InvoiceEarlyPayment
    from ..models.invoice_held_back import InvoiceHeldBack
    from ..models.invoice_line_item import InvoiceLineItem
    from ..models.invoice_payment_problem import InvoicePaymentProblem
    from ..models.invoice_payment_record import InvoicePaymentRecord
    from ..models.invoice_rate_warning import InvoiceRateWarning
    from ..models.invoice_rejection import InvoiceRejection
    from ..models.invoice_remittance import InvoiceRemittance
    from ..models.invoice_replacement_check import InvoiceReplacementCheck
    from ..models.invoice_resolution_proposal import InvoiceResolutionProposal
    from ..models.invoice_settlement import InvoiceSettlement
    from ..models.invoice_source_document import InvoiceSourceDocument
    from ..models.invoice_usage_line import InvoiceUsageLine
    from ..models.late_fee_terms import LateFeeTerms
    from ..models.no_po_comparison import NoPoComparison
    from ..models.payment_history_entry import PaymentHistoryEntry
    from ..models.remittance_check import RemittanceCheck
    from ..models.remittance_instructions import RemittanceInstructions
    from ..models.remove_invoice_replacement_link_result_party_details import (
        RemoveInvoiceReplacementLinkResultPartyDetails,
    )
    from ..models.remove_invoice_replacement_link_result_receipt_check_skipped import (
        RemoveInvoiceReplacementLinkResultReceiptCheckSkipped,
    )
    from ..models.remove_invoice_replacement_link_result_receipt_tolerance_applied import (
        RemoveInvoiceReplacementLinkResultReceiptToleranceApplied,
    )
    from ..models.uncredited_original import UncreditedOriginal


T = TypeVar("T", bound="RemoveInvoiceReplacementLinkResult")


@_attrs_define
class RemoveInvoiceReplacementLinkResult:
    """
    Attributes:
        id (str):
        replacement (Union[Unset, InvoiceReplacementCheck]):
        uncredited_originals (Union[Unset, List['UncreditedOriginal']]):
        supplier (Union[Unset, str]):
        buyer_org_id (Union[Unset, str]):
        supplier_org_id (Union[Unset, str]):
        created_at (Union[Unset, str]):
        cloud_provider (Union[Unset, RemoveInvoiceReplacementLinkResultCloudProvider]):
        late_fee_terms (Union[Unset, LateFeeTerms]):
        amount (Union[Unset, float]):
        settlement (Union[Unset, InvoiceSettlement]):
        approval_version (Union[Unset, float]):
        approval (Union[Unset, ApprovalChain]):
        supplier_connection_id (Union[Unset, str]):
        currency (Union[Unset, str]):
        buyer_org_name (Union[Unset, str]):
        buyer_region_name (Union[Unset, str]):
        supplier_region_name (Union[Unset, str]):
        contract_id (Union[Unset, str]):
        line_items (Union[Unset, List['InvoiceLineItem']]):
        po (Union[Unset, str]):
        po_line_no (Union[Unset, float]):
        bills_no_po_line (Union[Unset, bool]):
        party_details (Union[Unset, RemoveInvoiceReplacementLinkResultPartyDetails]):
        usage_amount (Union[Unset, float]):
        usage_amount_simulated (Union[Unset, bool]):
        usage_simulated_after_disconnect (Union[Unset, bool]):
        usage_currency (Union[Unset, str]):
        usage_source (Union[Unset, RemoveInvoiceReplacementLinkResultUsageSource]):
        usage_lines (Union[Unset, List['InvoiceUsageLine']]):
        tolerance_pct (Union[Unset, float]):
        match_status (Union[Unset, RemoveInvoiceReplacementLinkResultMatchStatus]):
        unverified_reason (Union[Unset, RemoveInvoiceReplacementLinkResultUnverifiedReason]):
        match_basis (Union[Unset, RemoveInvoiceReplacementLinkResultMatchBasis]):
        no_po_comparison (Union[Unset, NoPoComparison]):
        payment_route (Union[Unset, RemoveInvoiceReplacementLinkResultPaymentRoute]):
        receipt_check_skipped (Union[Unset, RemoveInvoiceReplacementLinkResultReceiptCheckSkipped]):
        receipt_tolerance_applied (Union[Unset, RemoveInvoiceReplacementLinkResultReceiptToleranceApplied]):
        match_type (Union[Unset, RemoveInvoiceReplacementLinkResultMatchType]):
        discrepancy_reason (Union[Unset, RemoveInvoiceReplacementLinkResultDiscrepancyReason]):
        control_findings (Union[Unset, List['InvoiceControlFinding']]):
        paid (Union[Unset, bool]):
        due_in_days (Union[Unset, float]):
        due_date (Union[Unset, str]):
        paid_at (Union[Unset, str]):
        payment (Union[Unset, InvoicePaymentRecord]):
        remittances (Union[Unset, List['InvoiceRemittance']]):
        payment_history (Union[Unset, List['PaymentHistoryEntry']]):
        payment_problem (Union[Unset, InvoicePaymentProblem]):
        receipt_confirmation_reminded_at (Union[Unset, str]):
        export_available_from (Union[Unset, str]):
        previous_exported_at (Union[Unset, str]):
        due_date_source (Union[Unset, RemoveInvoiceReplacementLinkResultDueDateSource]):
        early_payment (Union[Unset, InvoiceEarlyPayment]):
        contract_early_payment (Union[Unset, InvoiceEarlyPayment]):
        early_payment_credit_note_id (Union[Unset, str]):
        last_reminded_at (Union[Unset, str]):
        last_approver_reminded_at (Union[Unset, str]):
        rejection (Union[Unset, InvoiceRejection]):
        supplier_proposal (Union[Unset, InvoiceResolutionProposal]):
        replaces_invoice_id (Union[Unset, str]):
        replaces_invoice_ids (Union[Unset, List[str]]):
        replaced_by_invoice_ids (Union[Unset, List[str]]):
        possible_duplicates (Union[Unset, List['InvoiceDuplicateRef']]):
        duplicates_checked (Union[Unset, bool]):
        has_lookup_rows (Union[Unset, bool]):
        source (Union[Unset, RemoveInvoiceReplacementLinkResultSource]):
        cloud_connection_id (Union[Unset, str]):
        entered_by (Union[Unset, RemoveInvoiceReplacementLinkResultEnteredBy]):
        invoice_date (Union[Unset, str]):
        sod_excluded_keys (Union[Unset, List[str]]):
        submitted_format (Union[Unset, RemoveInvoiceReplacementLinkResultSubmittedFormat]):
        e_invoice (Union[Unset, EInvoiceSummary]):
        e_invoice_details (Union[Unset, InvoiceEInvoiceDetails]):
        e_invoice_buyer_downloaded_at (Union[Unset, str]):
        issued_in_billing_software (Union[Unset, bool]):
        submitted_by (Union[Unset, str]):
        feed_payload_hash (Union[Unset, str]):
        external_invoice_number (Union[Unset, str]):
        adjustments (Union[Unset, List['InvoiceAdjustment']]):
        tax_amount (Union[Unset, float]):
        tax_breakdown (Union[Unset, List['InvoiceBreakdownEntry']]):
        withholdings (Union[Unset, List['InvoiceBreakdownEntry']]):
        document_type (Union[Unset, RemoveInvoiceReplacementLinkResultDocumentType]):
        amends_invoice_id (Union[Unset, str]):
        amends_external_invoice_number (Union[Unset, str]):
        debit_note_ids (Union[Unset, List[str]]):
        invoice_kind (Union[Unset, RemoveInvoiceReplacementLinkResultInvoiceKind]):
        deductions (Union[Unset, List['InvoiceDeduction']]):
        credit_applications (Union[Unset, List['InvoiceCreditApplication']]):
        held_back (Union[Unset, InvoiceHeldBack]):
        credit_note_ids (Union[Unset, List[str]]):
        credit_version (Union[Unset, float]):
        payment_currency_amount (Union[Unset, InvoiceCurrencyAmount]):
        tax_currency_amount (Union[Unset, InvoiceCurrencyAmount]):
        rate_warnings (Union[Unset, List['InvoiceRateWarning']]):
        remittance_instructions (Union[Unset, RemittanceInstructions]):
        remittance_check (Union[Unset, RemittanceCheck]):
        bank_details_confirmation (Union[Unset, BankDetailsConfirmation]):
        bank_lane (Union[Unset, str]):
        source_document (Union[Unset, InvoiceSourceDocument]):
        has_original_pdf (Union[Unset, bool]):
        base_currency_amount (Union[Unset, InvoiceBaseCurrencyAmount]):
        viewer_is_supplier_member (Union[Unset, bool]):
        next_approver_reminder_at (Union[Unset, str]):
    """

    id: str
    replacement: Union[Unset, "InvoiceReplacementCheck"] = UNSET
    uncredited_originals: Union[Unset, List["UncreditedOriginal"]] = UNSET
    supplier: Union[Unset, str] = UNSET
    buyer_org_id: Union[Unset, str] = UNSET
    supplier_org_id: Union[Unset, str] = UNSET
    created_at: Union[Unset, str] = UNSET
    cloud_provider: Union[Unset, RemoveInvoiceReplacementLinkResultCloudProvider] = (
        UNSET
    )
    late_fee_terms: Union[Unset, "LateFeeTerms"] = UNSET
    amount: Union[Unset, float] = UNSET
    settlement: Union[Unset, "InvoiceSettlement"] = UNSET
    approval_version: Union[Unset, float] = UNSET
    approval: Union[Unset, "ApprovalChain"] = UNSET
    supplier_connection_id: Union[Unset, str] = UNSET
    currency: Union[Unset, str] = UNSET
    buyer_org_name: Union[Unset, str] = UNSET
    buyer_region_name: Union[Unset, str] = UNSET
    supplier_region_name: Union[Unset, str] = UNSET
    contract_id: Union[Unset, str] = UNSET
    line_items: Union[Unset, List["InvoiceLineItem"]] = UNSET
    po: Union[Unset, str] = UNSET
    po_line_no: Union[Unset, float] = UNSET
    bills_no_po_line: Union[Unset, bool] = UNSET
    party_details: Union[Unset, "RemoveInvoiceReplacementLinkResultPartyDetails"] = (
        UNSET
    )
    usage_amount: Union[Unset, float] = UNSET
    usage_amount_simulated: Union[Unset, bool] = UNSET
    usage_simulated_after_disconnect: Union[Unset, bool] = UNSET
    usage_currency: Union[Unset, str] = UNSET
    usage_source: Union[Unset, RemoveInvoiceReplacementLinkResultUsageSource] = UNSET
    usage_lines: Union[Unset, List["InvoiceUsageLine"]] = UNSET
    tolerance_pct: Union[Unset, float] = UNSET
    match_status: Union[Unset, RemoveInvoiceReplacementLinkResultMatchStatus] = UNSET
    unverified_reason: Union[
        Unset, RemoveInvoiceReplacementLinkResultUnverifiedReason
    ] = UNSET
    match_basis: Union[Unset, RemoveInvoiceReplacementLinkResultMatchBasis] = UNSET
    no_po_comparison: Union[Unset, "NoPoComparison"] = UNSET
    payment_route: Union[Unset, RemoveInvoiceReplacementLinkResultPaymentRoute] = UNSET
    receipt_check_skipped: Union[
        Unset, "RemoveInvoiceReplacementLinkResultReceiptCheckSkipped"
    ] = UNSET
    receipt_tolerance_applied: Union[
        Unset, "RemoveInvoiceReplacementLinkResultReceiptToleranceApplied"
    ] = UNSET
    match_type: Union[Unset, RemoveInvoiceReplacementLinkResultMatchType] = UNSET
    discrepancy_reason: Union[
        Unset, RemoveInvoiceReplacementLinkResultDiscrepancyReason
    ] = UNSET
    control_findings: Union[Unset, List["InvoiceControlFinding"]] = UNSET
    paid: Union[Unset, bool] = UNSET
    due_in_days: Union[Unset, float] = UNSET
    due_date: Union[Unset, str] = UNSET
    paid_at: Union[Unset, str] = UNSET
    payment: Union[Unset, "InvoicePaymentRecord"] = UNSET
    remittances: Union[Unset, List["InvoiceRemittance"]] = UNSET
    payment_history: Union[Unset, List["PaymentHistoryEntry"]] = UNSET
    payment_problem: Union[Unset, "InvoicePaymentProblem"] = UNSET
    receipt_confirmation_reminded_at: Union[Unset, str] = UNSET
    export_available_from: Union[Unset, str] = UNSET
    previous_exported_at: Union[Unset, str] = UNSET
    due_date_source: Union[Unset, RemoveInvoiceReplacementLinkResultDueDateSource] = (
        UNSET
    )
    early_payment: Union[Unset, "InvoiceEarlyPayment"] = UNSET
    contract_early_payment: Union[Unset, "InvoiceEarlyPayment"] = UNSET
    early_payment_credit_note_id: Union[Unset, str] = UNSET
    last_reminded_at: Union[Unset, str] = UNSET
    last_approver_reminded_at: Union[Unset, str] = UNSET
    rejection: Union[Unset, "InvoiceRejection"] = UNSET
    supplier_proposal: Union[Unset, "InvoiceResolutionProposal"] = UNSET
    replaces_invoice_id: Union[Unset, str] = UNSET
    replaces_invoice_ids: Union[Unset, List[str]] = UNSET
    replaced_by_invoice_ids: Union[Unset, List[str]] = UNSET
    possible_duplicates: Union[Unset, List["InvoiceDuplicateRef"]] = UNSET
    duplicates_checked: Union[Unset, bool] = UNSET
    has_lookup_rows: Union[Unset, bool] = UNSET
    source: Union[Unset, RemoveInvoiceReplacementLinkResultSource] = UNSET
    cloud_connection_id: Union[Unset, str] = UNSET
    entered_by: Union[Unset, RemoveInvoiceReplacementLinkResultEnteredBy] = UNSET
    invoice_date: Union[Unset, str] = UNSET
    sod_excluded_keys: Union[Unset, List[str]] = UNSET
    submitted_format: Union[
        Unset, RemoveInvoiceReplacementLinkResultSubmittedFormat
    ] = UNSET
    e_invoice: Union[Unset, "EInvoiceSummary"] = UNSET
    e_invoice_details: Union[Unset, "InvoiceEInvoiceDetails"] = UNSET
    e_invoice_buyer_downloaded_at: Union[Unset, str] = UNSET
    issued_in_billing_software: Union[Unset, bool] = UNSET
    submitted_by: Union[Unset, str] = UNSET
    feed_payload_hash: Union[Unset, str] = UNSET
    external_invoice_number: Union[Unset, str] = UNSET
    adjustments: Union[Unset, List["InvoiceAdjustment"]] = UNSET
    tax_amount: Union[Unset, float] = UNSET
    tax_breakdown: Union[Unset, List["InvoiceBreakdownEntry"]] = UNSET
    withholdings: Union[Unset, List["InvoiceBreakdownEntry"]] = UNSET
    document_type: Union[Unset, RemoveInvoiceReplacementLinkResultDocumentType] = UNSET
    amends_invoice_id: Union[Unset, str] = UNSET
    amends_external_invoice_number: Union[Unset, str] = UNSET
    debit_note_ids: Union[Unset, List[str]] = UNSET
    invoice_kind: Union[Unset, RemoveInvoiceReplacementLinkResultInvoiceKind] = UNSET
    deductions: Union[Unset, List["InvoiceDeduction"]] = UNSET
    credit_applications: Union[Unset, List["InvoiceCreditApplication"]] = UNSET
    held_back: Union[Unset, "InvoiceHeldBack"] = UNSET
    credit_note_ids: Union[Unset, List[str]] = UNSET
    credit_version: Union[Unset, float] = UNSET
    payment_currency_amount: Union[Unset, "InvoiceCurrencyAmount"] = UNSET
    tax_currency_amount: Union[Unset, "InvoiceCurrencyAmount"] = UNSET
    rate_warnings: Union[Unset, List["InvoiceRateWarning"]] = UNSET
    remittance_instructions: Union[Unset, "RemittanceInstructions"] = UNSET
    remittance_check: Union[Unset, "RemittanceCheck"] = UNSET
    bank_details_confirmation: Union[Unset, "BankDetailsConfirmation"] = UNSET
    bank_lane: Union[Unset, str] = UNSET
    source_document: Union[Unset, "InvoiceSourceDocument"] = UNSET
    has_original_pdf: Union[Unset, bool] = UNSET
    base_currency_amount: Union[Unset, "InvoiceBaseCurrencyAmount"] = UNSET
    viewer_is_supplier_member: Union[Unset, bool] = UNSET
    next_approver_reminder_at: Union[Unset, str] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        id = self.id

        replacement: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.replacement, Unset):
            replacement = self.replacement.to_dict()

        uncredited_originals: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.uncredited_originals, Unset):
            uncredited_originals = []
            for uncredited_originals_item_data in self.uncredited_originals:
                uncredited_originals_item = uncredited_originals_item_data.to_dict()
                uncredited_originals.append(uncredited_originals_item)

        supplier = self.supplier

        buyer_org_id = self.buyer_org_id

        supplier_org_id = self.supplier_org_id

        created_at = self.created_at

        cloud_provider: Union[Unset, str] = UNSET
        if not isinstance(self.cloud_provider, Unset):
            cloud_provider = self.cloud_provider

        late_fee_terms: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.late_fee_terms, Unset):
            late_fee_terms = self.late_fee_terms.to_dict()

        amount = self.amount

        settlement: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.settlement, Unset):
            settlement = self.settlement.to_dict()

        approval_version = self.approval_version

        approval: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.approval, Unset):
            approval = self.approval.to_dict()

        supplier_connection_id = self.supplier_connection_id

        currency = self.currency

        buyer_org_name = self.buyer_org_name

        buyer_region_name = self.buyer_region_name

        supplier_region_name = self.supplier_region_name

        contract_id = self.contract_id

        line_items: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.line_items, Unset):
            line_items = []
            for line_items_item_data in self.line_items:
                line_items_item = line_items_item_data.to_dict()
                line_items.append(line_items_item)

        po = self.po

        po_line_no = self.po_line_no

        bills_no_po_line = self.bills_no_po_line

        party_details: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.party_details, Unset):
            party_details = self.party_details.to_dict()

        usage_amount = self.usage_amount

        usage_amount_simulated = self.usage_amount_simulated

        usage_simulated_after_disconnect = self.usage_simulated_after_disconnect

        usage_currency = self.usage_currency

        usage_source: Union[Unset, str] = UNSET
        if not isinstance(self.usage_source, Unset):
            usage_source = self.usage_source

        usage_lines: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.usage_lines, Unset):
            usage_lines = []
            for usage_lines_item_data in self.usage_lines:
                usage_lines_item = usage_lines_item_data.to_dict()
                usage_lines.append(usage_lines_item)

        tolerance_pct = self.tolerance_pct

        match_status: Union[Unset, str] = UNSET
        if not isinstance(self.match_status, Unset):
            match_status = self.match_status

        unverified_reason: Union[Unset, str] = UNSET
        if not isinstance(self.unverified_reason, Unset):
            unverified_reason = self.unverified_reason

        match_basis: Union[Unset, str] = UNSET
        if not isinstance(self.match_basis, Unset):
            match_basis = self.match_basis

        no_po_comparison: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.no_po_comparison, Unset):
            no_po_comparison = self.no_po_comparison.to_dict()

        payment_route: Union[Unset, str] = UNSET
        if not isinstance(self.payment_route, Unset):
            payment_route = self.payment_route

        receipt_check_skipped: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.receipt_check_skipped, Unset):
            receipt_check_skipped = self.receipt_check_skipped.to_dict()

        receipt_tolerance_applied: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.receipt_tolerance_applied, Unset):
            receipt_tolerance_applied = self.receipt_tolerance_applied.to_dict()

        match_type: Union[Unset, str] = UNSET
        if not isinstance(self.match_type, Unset):
            match_type = self.match_type

        discrepancy_reason: Union[Unset, str] = UNSET
        if not isinstance(self.discrepancy_reason, Unset):
            discrepancy_reason = self.discrepancy_reason

        control_findings: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.control_findings, Unset):
            control_findings = []
            for control_findings_item_data in self.control_findings:
                control_findings_item = control_findings_item_data.to_dict()
                control_findings.append(control_findings_item)

        paid = self.paid

        due_in_days = self.due_in_days

        due_date = self.due_date

        paid_at = self.paid_at

        payment: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.payment, Unset):
            payment = self.payment.to_dict()

        remittances: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.remittances, Unset):
            remittances = []
            for remittances_item_data in self.remittances:
                remittances_item = remittances_item_data.to_dict()
                remittances.append(remittances_item)

        payment_history: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.payment_history, Unset):
            payment_history = []
            for payment_history_item_data in self.payment_history:
                payment_history_item = payment_history_item_data.to_dict()
                payment_history.append(payment_history_item)

        payment_problem: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.payment_problem, Unset):
            payment_problem = self.payment_problem.to_dict()

        receipt_confirmation_reminded_at = self.receipt_confirmation_reminded_at

        export_available_from = self.export_available_from

        previous_exported_at = self.previous_exported_at

        due_date_source: Union[Unset, str] = UNSET
        if not isinstance(self.due_date_source, Unset):
            due_date_source = self.due_date_source

        early_payment: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.early_payment, Unset):
            early_payment = self.early_payment.to_dict()

        contract_early_payment: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.contract_early_payment, Unset):
            contract_early_payment = self.contract_early_payment.to_dict()

        early_payment_credit_note_id = self.early_payment_credit_note_id

        last_reminded_at = self.last_reminded_at

        last_approver_reminded_at = self.last_approver_reminded_at

        rejection: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.rejection, Unset):
            rejection = self.rejection.to_dict()

        supplier_proposal: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.supplier_proposal, Unset):
            supplier_proposal = self.supplier_proposal.to_dict()

        replaces_invoice_id = self.replaces_invoice_id

        replaces_invoice_ids: Union[Unset, List[str]] = UNSET
        if not isinstance(self.replaces_invoice_ids, Unset):
            replaces_invoice_ids = self.replaces_invoice_ids

        replaced_by_invoice_ids: Union[Unset, List[str]] = UNSET
        if not isinstance(self.replaced_by_invoice_ids, Unset):
            replaced_by_invoice_ids = self.replaced_by_invoice_ids

        possible_duplicates: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.possible_duplicates, Unset):
            possible_duplicates = []
            for possible_duplicates_item_data in self.possible_duplicates:
                possible_duplicates_item = possible_duplicates_item_data.to_dict()
                possible_duplicates.append(possible_duplicates_item)

        duplicates_checked = self.duplicates_checked

        has_lookup_rows = self.has_lookup_rows

        source: Union[Unset, str] = UNSET
        if not isinstance(self.source, Unset):
            source = self.source

        cloud_connection_id = self.cloud_connection_id

        entered_by: Union[Unset, str] = UNSET
        if not isinstance(self.entered_by, Unset):
            entered_by = self.entered_by

        invoice_date = self.invoice_date

        sod_excluded_keys: Union[Unset, List[str]] = UNSET
        if not isinstance(self.sod_excluded_keys, Unset):
            sod_excluded_keys = self.sod_excluded_keys

        submitted_format: Union[Unset, str] = UNSET
        if not isinstance(self.submitted_format, Unset):
            submitted_format = self.submitted_format

        e_invoice: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.e_invoice, Unset):
            e_invoice = self.e_invoice.to_dict()

        e_invoice_details: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.e_invoice_details, Unset):
            e_invoice_details = self.e_invoice_details.to_dict()

        e_invoice_buyer_downloaded_at = self.e_invoice_buyer_downloaded_at

        issued_in_billing_software = self.issued_in_billing_software

        submitted_by = self.submitted_by

        feed_payload_hash = self.feed_payload_hash

        external_invoice_number = self.external_invoice_number

        adjustments: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.adjustments, Unset):
            adjustments = []
            for adjustments_item_data in self.adjustments:
                adjustments_item = adjustments_item_data.to_dict()
                adjustments.append(adjustments_item)

        tax_amount = self.tax_amount

        tax_breakdown: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.tax_breakdown, Unset):
            tax_breakdown = []
            for tax_breakdown_item_data in self.tax_breakdown:
                tax_breakdown_item = tax_breakdown_item_data.to_dict()
                tax_breakdown.append(tax_breakdown_item)

        withholdings: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.withholdings, Unset):
            withholdings = []
            for withholdings_item_data in self.withholdings:
                withholdings_item = withholdings_item_data.to_dict()
                withholdings.append(withholdings_item)

        document_type: Union[Unset, str] = UNSET
        if not isinstance(self.document_type, Unset):
            document_type = self.document_type

        amends_invoice_id = self.amends_invoice_id

        amends_external_invoice_number = self.amends_external_invoice_number

        debit_note_ids: Union[Unset, List[str]] = UNSET
        if not isinstance(self.debit_note_ids, Unset):
            debit_note_ids = self.debit_note_ids

        invoice_kind: Union[Unset, str] = UNSET
        if not isinstance(self.invoice_kind, Unset):
            invoice_kind = self.invoice_kind

        deductions: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.deductions, Unset):
            deductions = []
            for deductions_item_data in self.deductions:
                deductions_item = deductions_item_data.to_dict()
                deductions.append(deductions_item)

        credit_applications: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.credit_applications, Unset):
            credit_applications = []
            for credit_applications_item_data in self.credit_applications:
                credit_applications_item = credit_applications_item_data.to_dict()
                credit_applications.append(credit_applications_item)

        held_back: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.held_back, Unset):
            held_back = self.held_back.to_dict()

        credit_note_ids: Union[Unset, List[str]] = UNSET
        if not isinstance(self.credit_note_ids, Unset):
            credit_note_ids = self.credit_note_ids

        credit_version = self.credit_version

        payment_currency_amount: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.payment_currency_amount, Unset):
            payment_currency_amount = self.payment_currency_amount.to_dict()

        tax_currency_amount: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.tax_currency_amount, Unset):
            tax_currency_amount = self.tax_currency_amount.to_dict()

        rate_warnings: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.rate_warnings, Unset):
            rate_warnings = []
            for rate_warnings_item_data in self.rate_warnings:
                rate_warnings_item = rate_warnings_item_data.to_dict()
                rate_warnings.append(rate_warnings_item)

        remittance_instructions: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.remittance_instructions, Unset):
            remittance_instructions = self.remittance_instructions.to_dict()

        remittance_check: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.remittance_check, Unset):
            remittance_check = self.remittance_check.to_dict()

        bank_details_confirmation: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.bank_details_confirmation, Unset):
            bank_details_confirmation = self.bank_details_confirmation.to_dict()

        bank_lane = self.bank_lane

        source_document: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.source_document, Unset):
            source_document = self.source_document.to_dict()

        has_original_pdf = self.has_original_pdf

        base_currency_amount: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.base_currency_amount, Unset):
            base_currency_amount = self.base_currency_amount.to_dict()

        viewer_is_supplier_member = self.viewer_is_supplier_member

        next_approver_reminder_at = self.next_approver_reminder_at

        field_dict: Dict[str, Any] = {}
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
        if settlement is not UNSET:
            field_dict["settlement"] = settlement
        if approval_version is not UNSET:
            field_dict["approvalVersion"] = approval_version
        if approval is not UNSET:
            field_dict["approval"] = approval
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
        if usage_amount is not UNSET:
            field_dict["usageAmount"] = usage_amount
        if usage_amount_simulated is not UNSET:
            field_dict["usageAmountSimulated"] = usage_amount_simulated
        if usage_simulated_after_disconnect is not UNSET:
            field_dict["usageSimulatedAfterDisconnect"] = (
                usage_simulated_after_disconnect
            )
        if usage_currency is not UNSET:
            field_dict["usageCurrency"] = usage_currency
        if usage_source is not UNSET:
            field_dict["usageSource"] = usage_source
        if usage_lines is not UNSET:
            field_dict["usageLines"] = usage_lines
        if tolerance_pct is not UNSET:
            field_dict["tolerancePct"] = tolerance_pct
        if match_status is not UNSET:
            field_dict["matchStatus"] = match_status
        if unverified_reason is not UNSET:
            field_dict["unverifiedReason"] = unverified_reason
        if match_basis is not UNSET:
            field_dict["matchBasis"] = match_basis
        if no_po_comparison is not UNSET:
            field_dict["noPoComparison"] = no_po_comparison
        if payment_route is not UNSET:
            field_dict["paymentRoute"] = payment_route
        if receipt_check_skipped is not UNSET:
            field_dict["receiptCheckSkipped"] = receipt_check_skipped
        if receipt_tolerance_applied is not UNSET:
            field_dict["receiptToleranceApplied"] = receipt_tolerance_applied
        if match_type is not UNSET:
            field_dict["matchType"] = match_type
        if discrepancy_reason is not UNSET:
            field_dict["discrepancyReason"] = discrepancy_reason
        if control_findings is not UNSET:
            field_dict["controlFindings"] = control_findings
        if paid is not UNSET:
            field_dict["paid"] = paid
        if due_in_days is not UNSET:
            field_dict["dueInDays"] = due_in_days
        if due_date is not UNSET:
            field_dict["dueDate"] = due_date
        if paid_at is not UNSET:
            field_dict["paidAt"] = paid_at
        if payment is not UNSET:
            field_dict["payment"] = payment
        if remittances is not UNSET:
            field_dict["remittances"] = remittances
        if payment_history is not UNSET:
            field_dict["paymentHistory"] = payment_history
        if payment_problem is not UNSET:
            field_dict["paymentProblem"] = payment_problem
        if receipt_confirmation_reminded_at is not UNSET:
            field_dict["receiptConfirmationRemindedAt"] = (
                receipt_confirmation_reminded_at
            )
        if export_available_from is not UNSET:
            field_dict["exportAvailableFrom"] = export_available_from
        if previous_exported_at is not UNSET:
            field_dict["previousExportedAt"] = previous_exported_at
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
        if cloud_connection_id is not UNSET:
            field_dict["cloudConnectionId"] = cloud_connection_id
        if entered_by is not UNSET:
            field_dict["enteredBy"] = entered_by
        if invoice_date is not UNSET:
            field_dict["invoiceDate"] = invoice_date
        if sod_excluded_keys is not UNSET:
            field_dict["sodExcludedKeys"] = sod_excluded_keys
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
        if submitted_by is not UNSET:
            field_dict["submittedBy"] = submitted_by
        if feed_payload_hash is not UNSET:
            field_dict["feedPayloadHash"] = feed_payload_hash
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
        if held_back is not UNSET:
            field_dict["heldBack"] = held_back
        if credit_note_ids is not UNSET:
            field_dict["creditNoteIds"] = credit_note_ids
        if credit_version is not UNSET:
            field_dict["creditVersion"] = credit_version
        if payment_currency_amount is not UNSET:
            field_dict["paymentCurrencyAmount"] = payment_currency_amount
        if tax_currency_amount is not UNSET:
            field_dict["taxCurrencyAmount"] = tax_currency_amount
        if rate_warnings is not UNSET:
            field_dict["rateWarnings"] = rate_warnings
        if remittance_instructions is not UNSET:
            field_dict["remittanceInstructions"] = remittance_instructions
        if remittance_check is not UNSET:
            field_dict["remittanceCheck"] = remittance_check
        if bank_details_confirmation is not UNSET:
            field_dict["bankDetailsConfirmation"] = bank_details_confirmation
        if bank_lane is not UNSET:
            field_dict["bankLane"] = bank_lane
        if source_document is not UNSET:
            field_dict["sourceDocument"] = source_document
        if has_original_pdf is not UNSET:
            field_dict["hasOriginalPdf"] = has_original_pdf
        if base_currency_amount is not UNSET:
            field_dict["baseCurrencyAmount"] = base_currency_amount
        if viewer_is_supplier_member is not UNSET:
            field_dict["viewerIsSupplierMember"] = viewer_is_supplier_member
        if next_approver_reminder_at is not UNSET:
            field_dict["nextApproverReminderAt"] = next_approver_reminder_at

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.approval_chain import ApprovalChain
        from ..models.bank_details_confirmation import BankDetailsConfirmation
        from ..models.e_invoice_summary import EInvoiceSummary
        from ..models.invoice_adjustment import InvoiceAdjustment
        from ..models.invoice_base_currency_amount import InvoiceBaseCurrencyAmount
        from ..models.invoice_breakdown_entry import InvoiceBreakdownEntry
        from ..models.invoice_control_finding import InvoiceControlFinding
        from ..models.invoice_credit_application import InvoiceCreditApplication
        from ..models.invoice_currency_amount import InvoiceCurrencyAmount
        from ..models.invoice_deduction import InvoiceDeduction
        from ..models.invoice_duplicate_ref import InvoiceDuplicateRef
        from ..models.invoice_e_invoice_details import InvoiceEInvoiceDetails
        from ..models.invoice_early_payment import InvoiceEarlyPayment
        from ..models.invoice_held_back import InvoiceHeldBack
        from ..models.invoice_line_item import InvoiceLineItem
        from ..models.invoice_payment_problem import InvoicePaymentProblem
        from ..models.invoice_payment_record import InvoicePaymentRecord
        from ..models.invoice_rate_warning import InvoiceRateWarning
        from ..models.invoice_rejection import InvoiceRejection
        from ..models.invoice_remittance import InvoiceRemittance
        from ..models.invoice_replacement_check import InvoiceReplacementCheck
        from ..models.invoice_resolution_proposal import InvoiceResolutionProposal
        from ..models.invoice_settlement import InvoiceSettlement
        from ..models.invoice_source_document import InvoiceSourceDocument
        from ..models.invoice_usage_line import InvoiceUsageLine
        from ..models.late_fee_terms import LateFeeTerms
        from ..models.no_po_comparison import NoPoComparison
        from ..models.payment_history_entry import PaymentHistoryEntry
        from ..models.remittance_check import RemittanceCheck
        from ..models.remittance_instructions import RemittanceInstructions
        from ..models.remove_invoice_replacement_link_result_party_details import (
            RemoveInvoiceReplacementLinkResultPartyDetails,
        )
        from ..models.remove_invoice_replacement_link_result_receipt_check_skipped import (
            RemoveInvoiceReplacementLinkResultReceiptCheckSkipped,
        )
        from ..models.remove_invoice_replacement_link_result_receipt_tolerance_applied import (
            RemoveInvoiceReplacementLinkResultReceiptToleranceApplied,
        )
        from ..models.uncredited_original import UncreditedOriginal

        d = src_dict.copy()
        id = d.pop("id")

        _replacement = d.pop("replacement", UNSET)
        replacement: Union[Unset, InvoiceReplacementCheck]
        if isinstance(_replacement, Unset):
            replacement = UNSET
        else:
            replacement = InvoiceReplacementCheck.from_dict(_replacement)

        uncredited_originals = []
        _uncredited_originals = d.pop("uncreditedOriginals", UNSET)
        for uncredited_originals_item_data in _uncredited_originals or []:
            uncredited_originals_item = UncreditedOriginal.from_dict(
                uncredited_originals_item_data
            )

            uncredited_originals.append(uncredited_originals_item)

        supplier = d.pop("supplier", UNSET)

        buyer_org_id = d.pop("buyerOrgId", UNSET)

        supplier_org_id = d.pop("supplierOrgId", UNSET)

        created_at = d.pop("createdAt", UNSET)

        _cloud_provider = d.pop("cloudProvider", UNSET)
        cloud_provider: Union[Unset, RemoveInvoiceReplacementLinkResultCloudProvider]
        if isinstance(_cloud_provider, Unset):
            cloud_provider = UNSET
        else:
            cloud_provider = (
                check_remove_invoice_replacement_link_result_cloud_provider(
                    _cloud_provider
                )
            )

        _late_fee_terms = d.pop("lateFeeTerms", UNSET)
        late_fee_terms: Union[Unset, LateFeeTerms]
        if isinstance(_late_fee_terms, Unset):
            late_fee_terms = UNSET
        else:
            late_fee_terms = LateFeeTerms.from_dict(_late_fee_terms)

        amount = d.pop("amount", UNSET)

        _settlement = d.pop("settlement", UNSET)
        settlement: Union[Unset, InvoiceSettlement]
        if isinstance(_settlement, Unset):
            settlement = UNSET
        else:
            settlement = InvoiceSettlement.from_dict(_settlement)

        approval_version = d.pop("approvalVersion", UNSET)

        _approval = d.pop("approval", UNSET)
        approval: Union[Unset, ApprovalChain]
        if isinstance(_approval, Unset):
            approval = UNSET
        else:
            approval = ApprovalChain.from_dict(_approval)

        supplier_connection_id = d.pop("supplierConnectionId", UNSET)

        currency = d.pop("currency", UNSET)

        buyer_org_name = d.pop("buyerOrgName", UNSET)

        buyer_region_name = d.pop("buyerRegionName", UNSET)

        supplier_region_name = d.pop("supplierRegionName", UNSET)

        contract_id = d.pop("contractId", UNSET)

        line_items = []
        _line_items = d.pop("lineItems", UNSET)
        for line_items_item_data in _line_items or []:
            line_items_item = InvoiceLineItem.from_dict(line_items_item_data)

            line_items.append(line_items_item)

        po = d.pop("po", UNSET)

        po_line_no = d.pop("poLineNo", UNSET)

        bills_no_po_line = d.pop("billsNoPoLine", UNSET)

        _party_details = d.pop("partyDetails", UNSET)
        party_details: Union[Unset, RemoveInvoiceReplacementLinkResultPartyDetails]
        if isinstance(_party_details, Unset):
            party_details = UNSET
        else:
            party_details = RemoveInvoiceReplacementLinkResultPartyDetails.from_dict(
                _party_details
            )

        usage_amount = d.pop("usageAmount", UNSET)

        usage_amount_simulated = d.pop("usageAmountSimulated", UNSET)

        usage_simulated_after_disconnect = d.pop("usageSimulatedAfterDisconnect", UNSET)

        usage_currency = d.pop("usageCurrency", UNSET)

        _usage_source = d.pop("usageSource", UNSET)
        usage_source: Union[Unset, RemoveInvoiceReplacementLinkResultUsageSource]
        if isinstance(_usage_source, Unset):
            usage_source = UNSET
        else:
            usage_source = check_remove_invoice_replacement_link_result_usage_source(
                _usage_source
            )

        usage_lines = []
        _usage_lines = d.pop("usageLines", UNSET)
        for usage_lines_item_data in _usage_lines or []:
            usage_lines_item = InvoiceUsageLine.from_dict(usage_lines_item_data)

            usage_lines.append(usage_lines_item)

        tolerance_pct = d.pop("tolerancePct", UNSET)

        _match_status = d.pop("matchStatus", UNSET)
        match_status: Union[Unset, RemoveInvoiceReplacementLinkResultMatchStatus]
        if isinstance(_match_status, Unset):
            match_status = UNSET
        else:
            match_status = check_remove_invoice_replacement_link_result_match_status(
                _match_status
            )

        _unverified_reason = d.pop("unverifiedReason", UNSET)
        unverified_reason: Union[
            Unset, RemoveInvoiceReplacementLinkResultUnverifiedReason
        ]
        if isinstance(_unverified_reason, Unset):
            unverified_reason = UNSET
        else:
            unverified_reason = (
                check_remove_invoice_replacement_link_result_unverified_reason(
                    _unverified_reason
                )
            )

        _match_basis = d.pop("matchBasis", UNSET)
        match_basis: Union[Unset, RemoveInvoiceReplacementLinkResultMatchBasis]
        if isinstance(_match_basis, Unset):
            match_basis = UNSET
        else:
            match_basis = check_remove_invoice_replacement_link_result_match_basis(
                _match_basis
            )

        _no_po_comparison = d.pop("noPoComparison", UNSET)
        no_po_comparison: Union[Unset, NoPoComparison]
        if isinstance(_no_po_comparison, Unset):
            no_po_comparison = UNSET
        else:
            no_po_comparison = NoPoComparison.from_dict(_no_po_comparison)

        _payment_route = d.pop("paymentRoute", UNSET)
        payment_route: Union[Unset, RemoveInvoiceReplacementLinkResultPaymentRoute]
        if isinstance(_payment_route, Unset):
            payment_route = UNSET
        else:
            payment_route = check_remove_invoice_replacement_link_result_payment_route(
                _payment_route
            )

        _receipt_check_skipped = d.pop("receiptCheckSkipped", UNSET)
        receipt_check_skipped: Union[
            Unset, RemoveInvoiceReplacementLinkResultReceiptCheckSkipped
        ]
        if isinstance(_receipt_check_skipped, Unset):
            receipt_check_skipped = UNSET
        else:
            receipt_check_skipped = (
                RemoveInvoiceReplacementLinkResultReceiptCheckSkipped.from_dict(
                    _receipt_check_skipped
                )
            )

        _receipt_tolerance_applied = d.pop("receiptToleranceApplied", UNSET)
        receipt_tolerance_applied: Union[
            Unset, RemoveInvoiceReplacementLinkResultReceiptToleranceApplied
        ]
        if isinstance(_receipt_tolerance_applied, Unset):
            receipt_tolerance_applied = UNSET
        else:
            receipt_tolerance_applied = (
                RemoveInvoiceReplacementLinkResultReceiptToleranceApplied.from_dict(
                    _receipt_tolerance_applied
                )
            )

        _match_type = d.pop("matchType", UNSET)
        match_type: Union[Unset, RemoveInvoiceReplacementLinkResultMatchType]
        if isinstance(_match_type, Unset):
            match_type = UNSET
        else:
            match_type = check_remove_invoice_replacement_link_result_match_type(
                _match_type
            )

        _discrepancy_reason = d.pop("discrepancyReason", UNSET)
        discrepancy_reason: Union[
            Unset, RemoveInvoiceReplacementLinkResultDiscrepancyReason
        ]
        if isinstance(_discrepancy_reason, Unset):
            discrepancy_reason = UNSET
        else:
            discrepancy_reason = (
                check_remove_invoice_replacement_link_result_discrepancy_reason(
                    _discrepancy_reason
                )
            )

        control_findings = []
        _control_findings = d.pop("controlFindings", UNSET)
        for control_findings_item_data in _control_findings or []:
            control_findings_item = InvoiceControlFinding.from_dict(
                control_findings_item_data
            )

            control_findings.append(control_findings_item)

        paid = d.pop("paid", UNSET)

        due_in_days = d.pop("dueInDays", UNSET)

        due_date = d.pop("dueDate", UNSET)

        paid_at = d.pop("paidAt", UNSET)

        _payment = d.pop("payment", UNSET)
        payment: Union[Unset, InvoicePaymentRecord]
        if isinstance(_payment, Unset):
            payment = UNSET
        else:
            payment = InvoicePaymentRecord.from_dict(_payment)

        remittances = []
        _remittances = d.pop("remittances", UNSET)
        for remittances_item_data in _remittances or []:
            remittances_item = InvoiceRemittance.from_dict(remittances_item_data)

            remittances.append(remittances_item)

        payment_history = []
        _payment_history = d.pop("paymentHistory", UNSET)
        for payment_history_item_data in _payment_history or []:
            payment_history_item = PaymentHistoryEntry.from_dict(
                payment_history_item_data
            )

            payment_history.append(payment_history_item)

        _payment_problem = d.pop("paymentProblem", UNSET)
        payment_problem: Union[Unset, InvoicePaymentProblem]
        if isinstance(_payment_problem, Unset):
            payment_problem = UNSET
        else:
            payment_problem = InvoicePaymentProblem.from_dict(_payment_problem)

        receipt_confirmation_reminded_at = d.pop("receiptConfirmationRemindedAt", UNSET)

        export_available_from = d.pop("exportAvailableFrom", UNSET)

        previous_exported_at = d.pop("previousExportedAt", UNSET)

        _due_date_source = d.pop("dueDateSource", UNSET)
        due_date_source: Union[Unset, RemoveInvoiceReplacementLinkResultDueDateSource]
        if isinstance(_due_date_source, Unset):
            due_date_source = UNSET
        else:
            due_date_source = (
                check_remove_invoice_replacement_link_result_due_date_source(
                    _due_date_source
                )
            )

        _early_payment = d.pop("earlyPayment", UNSET)
        early_payment: Union[Unset, InvoiceEarlyPayment]
        if isinstance(_early_payment, Unset):
            early_payment = UNSET
        else:
            early_payment = InvoiceEarlyPayment.from_dict(_early_payment)

        _contract_early_payment = d.pop("contractEarlyPayment", UNSET)
        contract_early_payment: Union[Unset, InvoiceEarlyPayment]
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
        rejection: Union[Unset, InvoiceRejection]
        if isinstance(_rejection, Unset):
            rejection = UNSET
        else:
            rejection = InvoiceRejection.from_dict(_rejection)

        _supplier_proposal = d.pop("supplierProposal", UNSET)
        supplier_proposal: Union[Unset, InvoiceResolutionProposal]
        if isinstance(_supplier_proposal, Unset):
            supplier_proposal = UNSET
        else:
            supplier_proposal = InvoiceResolutionProposal.from_dict(_supplier_proposal)

        replaces_invoice_id = d.pop("replacesInvoiceId", UNSET)

        replaces_invoice_ids = cast(List[str], d.pop("replacesInvoiceIds", UNSET))

        replaced_by_invoice_ids = cast(List[str], d.pop("replacedByInvoiceIds", UNSET))

        possible_duplicates = []
        _possible_duplicates = d.pop("possibleDuplicates", UNSET)
        for possible_duplicates_item_data in _possible_duplicates or []:
            possible_duplicates_item = InvoiceDuplicateRef.from_dict(
                possible_duplicates_item_data
            )

            possible_duplicates.append(possible_duplicates_item)

        duplicates_checked = d.pop("duplicatesChecked", UNSET)

        has_lookup_rows = d.pop("hasLookupRows", UNSET)

        _source = d.pop("source", UNSET)
        source: Union[Unset, RemoveInvoiceReplacementLinkResultSource]
        if isinstance(_source, Unset):
            source = UNSET
        else:
            source = check_remove_invoice_replacement_link_result_source(_source)

        cloud_connection_id = d.pop("cloudConnectionId", UNSET)

        _entered_by = d.pop("enteredBy", UNSET)
        entered_by: Union[Unset, RemoveInvoiceReplacementLinkResultEnteredBy]
        if isinstance(_entered_by, Unset):
            entered_by = UNSET
        else:
            entered_by = check_remove_invoice_replacement_link_result_entered_by(
                _entered_by
            )

        invoice_date = d.pop("invoiceDate", UNSET)

        sod_excluded_keys = cast(List[str], d.pop("sodExcludedKeys", UNSET))

        _submitted_format = d.pop("submittedFormat", UNSET)
        submitted_format: Union[
            Unset, RemoveInvoiceReplacementLinkResultSubmittedFormat
        ]
        if isinstance(_submitted_format, Unset):
            submitted_format = UNSET
        else:
            submitted_format = (
                check_remove_invoice_replacement_link_result_submitted_format(
                    _submitted_format
                )
            )

        _e_invoice = d.pop("eInvoice", UNSET)
        e_invoice: Union[Unset, EInvoiceSummary]
        if isinstance(_e_invoice, Unset):
            e_invoice = UNSET
        else:
            e_invoice = EInvoiceSummary.from_dict(_e_invoice)

        _e_invoice_details = d.pop("eInvoiceDetails", UNSET)
        e_invoice_details: Union[Unset, InvoiceEInvoiceDetails]
        if isinstance(_e_invoice_details, Unset):
            e_invoice_details = UNSET
        else:
            e_invoice_details = InvoiceEInvoiceDetails.from_dict(_e_invoice_details)

        e_invoice_buyer_downloaded_at = d.pop("eInvoiceBuyerDownloadedAt", UNSET)

        issued_in_billing_software = d.pop("issuedInBillingSoftware", UNSET)

        submitted_by = d.pop("submittedBy", UNSET)

        feed_payload_hash = d.pop("feedPayloadHash", UNSET)

        external_invoice_number = d.pop("externalInvoiceNumber", UNSET)

        adjustments = []
        _adjustments = d.pop("adjustments", UNSET)
        for adjustments_item_data in _adjustments or []:
            adjustments_item = InvoiceAdjustment.from_dict(adjustments_item_data)

            adjustments.append(adjustments_item)

        tax_amount = d.pop("taxAmount", UNSET)

        tax_breakdown = []
        _tax_breakdown = d.pop("taxBreakdown", UNSET)
        for tax_breakdown_item_data in _tax_breakdown or []:
            tax_breakdown_item = InvoiceBreakdownEntry.from_dict(
                tax_breakdown_item_data
            )

            tax_breakdown.append(tax_breakdown_item)

        withholdings = []
        _withholdings = d.pop("withholdings", UNSET)
        for withholdings_item_data in _withholdings or []:
            withholdings_item = InvoiceBreakdownEntry.from_dict(withholdings_item_data)

            withholdings.append(withholdings_item)

        _document_type = d.pop("documentType", UNSET)
        document_type: Union[Unset, RemoveInvoiceReplacementLinkResultDocumentType]
        if isinstance(_document_type, Unset):
            document_type = UNSET
        else:
            document_type = check_remove_invoice_replacement_link_result_document_type(
                _document_type
            )

        amends_invoice_id = d.pop("amendsInvoiceId", UNSET)

        amends_external_invoice_number = d.pop("amendsExternalInvoiceNumber", UNSET)

        debit_note_ids = cast(List[str], d.pop("debitNoteIds", UNSET))

        _invoice_kind = d.pop("invoiceKind", UNSET)
        invoice_kind: Union[Unset, RemoveInvoiceReplacementLinkResultInvoiceKind]
        if isinstance(_invoice_kind, Unset):
            invoice_kind = UNSET
        else:
            invoice_kind = check_remove_invoice_replacement_link_result_invoice_kind(
                _invoice_kind
            )

        deductions = []
        _deductions = d.pop("deductions", UNSET)
        for deductions_item_data in _deductions or []:
            deductions_item = InvoiceDeduction.from_dict(deductions_item_data)

            deductions.append(deductions_item)

        credit_applications = []
        _credit_applications = d.pop("creditApplications", UNSET)
        for credit_applications_item_data in _credit_applications or []:
            credit_applications_item = InvoiceCreditApplication.from_dict(
                credit_applications_item_data
            )

            credit_applications.append(credit_applications_item)

        _held_back = d.pop("heldBack", UNSET)
        held_back: Union[Unset, InvoiceHeldBack]
        if isinstance(_held_back, Unset):
            held_back = UNSET
        else:
            held_back = InvoiceHeldBack.from_dict(_held_back)

        credit_note_ids = cast(List[str], d.pop("creditNoteIds", UNSET))

        credit_version = d.pop("creditVersion", UNSET)

        _payment_currency_amount = d.pop("paymentCurrencyAmount", UNSET)
        payment_currency_amount: Union[Unset, InvoiceCurrencyAmount]
        if isinstance(_payment_currency_amount, Unset):
            payment_currency_amount = UNSET
        else:
            payment_currency_amount = InvoiceCurrencyAmount.from_dict(
                _payment_currency_amount
            )

        _tax_currency_amount = d.pop("taxCurrencyAmount", UNSET)
        tax_currency_amount: Union[Unset, InvoiceCurrencyAmount]
        if isinstance(_tax_currency_amount, Unset):
            tax_currency_amount = UNSET
        else:
            tax_currency_amount = InvoiceCurrencyAmount.from_dict(_tax_currency_amount)

        rate_warnings = []
        _rate_warnings = d.pop("rateWarnings", UNSET)
        for rate_warnings_item_data in _rate_warnings or []:
            rate_warnings_item = InvoiceRateWarning.from_dict(rate_warnings_item_data)

            rate_warnings.append(rate_warnings_item)

        _remittance_instructions = d.pop("remittanceInstructions", UNSET)
        remittance_instructions: Union[Unset, RemittanceInstructions]
        if isinstance(_remittance_instructions, Unset):
            remittance_instructions = UNSET
        else:
            remittance_instructions = RemittanceInstructions.from_dict(
                _remittance_instructions
            )

        _remittance_check = d.pop("remittanceCheck", UNSET)
        remittance_check: Union[Unset, RemittanceCheck]
        if isinstance(_remittance_check, Unset):
            remittance_check = UNSET
        else:
            remittance_check = RemittanceCheck.from_dict(_remittance_check)

        _bank_details_confirmation = d.pop("bankDetailsConfirmation", UNSET)
        bank_details_confirmation: Union[Unset, BankDetailsConfirmation]
        if isinstance(_bank_details_confirmation, Unset):
            bank_details_confirmation = UNSET
        else:
            bank_details_confirmation = BankDetailsConfirmation.from_dict(
                _bank_details_confirmation
            )

        bank_lane = d.pop("bankLane", UNSET)

        _source_document = d.pop("sourceDocument", UNSET)
        source_document: Union[Unset, InvoiceSourceDocument]
        if isinstance(_source_document, Unset):
            source_document = UNSET
        else:
            source_document = InvoiceSourceDocument.from_dict(_source_document)

        has_original_pdf = d.pop("hasOriginalPdf", UNSET)

        _base_currency_amount = d.pop("baseCurrencyAmount", UNSET)
        base_currency_amount: Union[Unset, InvoiceBaseCurrencyAmount]
        if isinstance(_base_currency_amount, Unset):
            base_currency_amount = UNSET
        else:
            base_currency_amount = InvoiceBaseCurrencyAmount.from_dict(
                _base_currency_amount
            )

        viewer_is_supplier_member = d.pop("viewerIsSupplierMember", UNSET)

        next_approver_reminder_at = d.pop("nextApproverReminderAt", UNSET)

        remove_invoice_replacement_link_result = cls(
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
            settlement=settlement,
            approval_version=approval_version,
            approval=approval,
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
            usage_amount=usage_amount,
            usage_amount_simulated=usage_amount_simulated,
            usage_simulated_after_disconnect=usage_simulated_after_disconnect,
            usage_currency=usage_currency,
            usage_source=usage_source,
            usage_lines=usage_lines,
            tolerance_pct=tolerance_pct,
            match_status=match_status,
            unverified_reason=unverified_reason,
            match_basis=match_basis,
            no_po_comparison=no_po_comparison,
            payment_route=payment_route,
            receipt_check_skipped=receipt_check_skipped,
            receipt_tolerance_applied=receipt_tolerance_applied,
            match_type=match_type,
            discrepancy_reason=discrepancy_reason,
            control_findings=control_findings,
            paid=paid,
            due_in_days=due_in_days,
            due_date=due_date,
            paid_at=paid_at,
            payment=payment,
            remittances=remittances,
            payment_history=payment_history,
            payment_problem=payment_problem,
            receipt_confirmation_reminded_at=receipt_confirmation_reminded_at,
            export_available_from=export_available_from,
            previous_exported_at=previous_exported_at,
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
            cloud_connection_id=cloud_connection_id,
            entered_by=entered_by,
            invoice_date=invoice_date,
            sod_excluded_keys=sod_excluded_keys,
            submitted_format=submitted_format,
            e_invoice=e_invoice,
            e_invoice_details=e_invoice_details,
            e_invoice_buyer_downloaded_at=e_invoice_buyer_downloaded_at,
            issued_in_billing_software=issued_in_billing_software,
            submitted_by=submitted_by,
            feed_payload_hash=feed_payload_hash,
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
            held_back=held_back,
            credit_note_ids=credit_note_ids,
            credit_version=credit_version,
            payment_currency_amount=payment_currency_amount,
            tax_currency_amount=tax_currency_amount,
            rate_warnings=rate_warnings,
            remittance_instructions=remittance_instructions,
            remittance_check=remittance_check,
            bank_details_confirmation=bank_details_confirmation,
            bank_lane=bank_lane,
            source_document=source_document,
            has_original_pdf=has_original_pdf,
            base_currency_amount=base_currency_amount,
            viewer_is_supplier_member=viewer_is_supplier_member,
            next_approver_reminder_at=next_approver_reminder_at,
        )

        remove_invoice_replacement_link_result.additional_properties = d
        return remove_invoice_replacement_link_result

    @property
    def additional_keys(self) -> List[str]:
        return list(self.additional_properties.keys())

    def __getitem__(self, key: str) -> Any:
        return self.additional_properties[key]

    def __setitem__(self, key: str, value: Any) -> None:
        self.additional_properties[key] = value

    def __delitem__(self, key: str) -> None:
        del self.additional_properties[key]

    def __contains__(self, key: str) -> bool:
        return key in self.additional_properties
