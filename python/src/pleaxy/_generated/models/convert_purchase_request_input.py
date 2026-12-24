from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.convert_purchase_request_input_matching import (
    ConvertPurchaseRequestInputMatching,
    check_convert_purchase_request_input_matching,
)
from ..models.convert_purchase_request_input_provider import (
    ConvertPurchaseRequestInputProvider,
    check_convert_purchase_request_input_provider,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.bill_to_party_input import BillToPartyInput
    from ..models.line_item_input import LineItemInput
    from ..models.payer_account_ref_input import PayerAccountRefInput


T = TypeVar("T", bound="ConvertPurchaseRequestInput")


@_attrs_define
class ConvertPurchaseRequestInput:
    """
    Attributes:
        po_number (str | Unset): Custom PO number to use as this PO's id instead of an auto-generated one (e.g.
            'PO-2026-0042'). Must be unique within the region.
        supplier (str | Unset): Supplier / counterparty name
        matching (ConvertPurchaseRequestInputMatching | Unset): How the order's invoices are matched: two_way against
            the order and its contract; three_way also against what was received (goods receipts and service entry sheets).
            Defaults to what the workspace's matching setting suggests (GET .../matching-policy). Refused for a cloud
            provider's order, which is matched against usage, and, when the setting lets only administrators change it, for
            anything but the default from anyone else.
        receiver_employee_key (str | Unset): Who confirms delivery: someone in this workspace, by employee key. Defaults
            to whoever raises the order. Used with three_way matching.
        supplier_region_id (str | Unset): regionId of the onboarded supplier org this PO is issued to, if known. The
            buyer must hold an approved SupplierConnection to this supplier; the server rejects a region it isn't connected
            to. Links the PO to that org's real supplier workspace instead of just its free-text `supplier` name - see
            WorkspacesService.getSupplierWorkspace.
        supplier_connection_id (str | Unset): The id of a supplier on your Suppliers list (not rejected, not a cloud
            provider) this PO is for - see GET .../suppliers. One approved with a Pleaxy account is treated as its
            supplierRegionId. Any other (not invited yet, invited, onboarding) is named by its record: its invoices match
            the PO by id, the PO is emailed to its contact, and sending it invites a supplier not invited yet. The record's
            name replaces `supplier`. Not with supplierRegionId, provider or supplierContactEmail.
        currency (str | Unset): ISO 4217: the currency the order is priced in. To a supplier with an account
            (supplierRegionId), one its region prices in, its main currency by default (400 PO_CURRENCY_NOT_OFFERED
            otherwise). To a cloud provider or a supplier not on Pleaxy yet, any code; by default that supplier's "Bills in"
            currency, else your workspace's. An order in a currency other than your workspace's goes through every approval
            step and is never auto-approved.
        provider (ConvertPurchaseRequestInputProvider | Unset):
        payer_accounts (list[PayerAccountRefInput] | Unset): Only with `provider`: this region's cloud connections of
            that provider the PO applies to, by `id`. A connection still being set up is refused. The PO stores each
            connection's own label and detail; any sent here are ignored.
        bill_to_party (BillToPartyInput | Unset):
        bill_to (str | Unset): Use `billToParty`. A one-line bill-to address for the buyer's company, kept as typed;
            ignored when `billToParty` is sent.
        cost_center (str | Unset): The cost center: when the workspace keeps a cost center list, a code or name on it
            (stored as the list's code; a closed one is refused); otherwise free text. An empty string clears it.
        gl_code (str | Unset): The GL account (spend category) the order books to, when it isn't its cost center's.
            Approval steps can route by it. An empty string clears it.
        budget_owner (str | Unset):
        blanket (bool | Unset): A blanket order: billed as used, up to its amount. Its amount never uses the cost
            center's budget at once; expectedMonthly does, month by month, and its invoices as they are approved. Cloud-
            provider orders are blanket orders either way.
        expected_monthly (float | Unset): A blanket or cloud order's expected billing each month, in the order's
            currency: what its cost center's budget reserves for it.
        buyer_name (str | Unset):
        supplier_site (str | Unset):
        supplier_contact_email (str | Unset): Only for a supplier not on Pleaxy (no supplierRegionId or provider): their
            contact email. When the PO is sent (now, or when a draft is submitted), Pleaxy invites them - or links the
            supplier this workspace already has.
        notes (str | Unset):
        contract_id (str | Unset): One of this workspace's contracts this order falls under: active, and with the
            order's supplier (400 otherwise). Optional. Invoices against the order are checked against it.
        quote_import_id (str | Unset): The quote import (POST .../quote-imports) holding the supplier's quote this order
            is raised from. Its upload must have finished. Optional.
        sow_import_id (str | Unset): The quote import (POST .../quote-imports) holding the statement of work this order
            is for: its scope, milestones and acceptance. Its upload must have finished. Optional, and independent of
            quoteImportId.
        draft (bool | Unset): Save as a draft instead of submitting for approval. Submit it later with
            SubmitPurchaseOrderDraft.
        line_items (list[LineItemInput] | Unset):
    """

    po_number: str | Unset = UNSET
    supplier: str | Unset = UNSET
    matching: ConvertPurchaseRequestInputMatching | Unset = UNSET
    receiver_employee_key: str | Unset = UNSET
    supplier_region_id: str | Unset = UNSET
    supplier_connection_id: str | Unset = UNSET
    currency: str | Unset = UNSET
    provider: ConvertPurchaseRequestInputProvider | Unset = UNSET
    payer_accounts: list[PayerAccountRefInput] | Unset = UNSET
    bill_to_party: BillToPartyInput | Unset = UNSET
    bill_to: str | Unset = UNSET
    cost_center: str | Unset = UNSET
    gl_code: str | Unset = UNSET
    budget_owner: str | Unset = UNSET
    blanket: bool | Unset = UNSET
    expected_monthly: float | Unset = UNSET
    buyer_name: str | Unset = UNSET
    supplier_site: str | Unset = UNSET
    supplier_contact_email: str | Unset = UNSET
    notes: str | Unset = UNSET
    contract_id: str | Unset = UNSET
    quote_import_id: str | Unset = UNSET
    sow_import_id: str | Unset = UNSET
    draft: bool | Unset = UNSET
    line_items: list[LineItemInput] | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        po_number = self.po_number

        supplier = self.supplier

        matching: str | Unset = UNSET
        if not isinstance(self.matching, Unset):
            matching = self.matching

        receiver_employee_key = self.receiver_employee_key

        supplier_region_id = self.supplier_region_id

        supplier_connection_id = self.supplier_connection_id

        currency = self.currency

        provider: str | Unset = UNSET
        if not isinstance(self.provider, Unset):
            provider = self.provider

        payer_accounts: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.payer_accounts, Unset):
            payer_accounts = []
            for payer_accounts_item_data in self.payer_accounts:
                payer_accounts_item = payer_accounts_item_data.to_dict()
                payer_accounts.append(payer_accounts_item)

        bill_to_party: dict[str, Any] | Unset = UNSET
        if not isinstance(self.bill_to_party, Unset):
            bill_to_party = self.bill_to_party.to_dict()

        bill_to = self.bill_to

        cost_center = self.cost_center

        gl_code = self.gl_code

        budget_owner = self.budget_owner

        blanket = self.blanket

        expected_monthly = self.expected_monthly

        buyer_name = self.buyer_name

        supplier_site = self.supplier_site

        supplier_contact_email = self.supplier_contact_email

        notes = self.notes

        contract_id = self.contract_id

        quote_import_id = self.quote_import_id

        sow_import_id = self.sow_import_id

        draft = self.draft

        line_items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.line_items, Unset):
            line_items = []
            for line_items_item_data in self.line_items:
                line_items_item = line_items_item_data.to_dict()
                line_items.append(line_items_item)

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if po_number is not UNSET:
            field_dict["poNumber"] = po_number
        if supplier is not UNSET:
            field_dict["supplier"] = supplier
        if matching is not UNSET:
            field_dict["matching"] = matching
        if receiver_employee_key is not UNSET:
            field_dict["receiverEmployeeKey"] = receiver_employee_key
        if supplier_region_id is not UNSET:
            field_dict["supplierRegionId"] = supplier_region_id
        if supplier_connection_id is not UNSET:
            field_dict["supplierConnectionId"] = supplier_connection_id
        if currency is not UNSET:
            field_dict["currency"] = currency
        if provider is not UNSET:
            field_dict["provider"] = provider
        if payer_accounts is not UNSET:
            field_dict["payerAccounts"] = payer_accounts
        if bill_to_party is not UNSET:
            field_dict["billToParty"] = bill_to_party
        if bill_to is not UNSET:
            field_dict["billTo"] = bill_to
        if cost_center is not UNSET:
            field_dict["costCenter"] = cost_center
        if gl_code is not UNSET:
            field_dict["glCode"] = gl_code
        if budget_owner is not UNSET:
            field_dict["budgetOwner"] = budget_owner
        if blanket is not UNSET:
            field_dict["blanket"] = blanket
        if expected_monthly is not UNSET:
            field_dict["expectedMonthly"] = expected_monthly
        if buyer_name is not UNSET:
            field_dict["buyerName"] = buyer_name
        if supplier_site is not UNSET:
            field_dict["supplierSite"] = supplier_site
        if supplier_contact_email is not UNSET:
            field_dict["supplierContactEmail"] = supplier_contact_email
        if notes is not UNSET:
            field_dict["notes"] = notes
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if quote_import_id is not UNSET:
            field_dict["quoteImportId"] = quote_import_id
        if sow_import_id is not UNSET:
            field_dict["sowImportId"] = sow_import_id
        if draft is not UNSET:
            field_dict["draft"] = draft
        if line_items is not UNSET:
            field_dict["lineItems"] = line_items

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.bill_to_party_input import BillToPartyInput
        from ..models.line_item_input import LineItemInput
        from ..models.payer_account_ref_input import PayerAccountRefInput

        d = dict(src_dict)
        po_number = d.pop("poNumber", UNSET)

        supplier = d.pop("supplier", UNSET)

        _matching = d.pop("matching", UNSET)
        matching: ConvertPurchaseRequestInputMatching | Unset
        if isinstance(_matching, Unset):
            matching = UNSET
        else:
            matching = check_convert_purchase_request_input_matching(_matching)

        receiver_employee_key = d.pop("receiverEmployeeKey", UNSET)

        supplier_region_id = d.pop("supplierRegionId", UNSET)

        supplier_connection_id = d.pop("supplierConnectionId", UNSET)

        currency = d.pop("currency", UNSET)

        _provider = d.pop("provider", UNSET)
        provider: ConvertPurchaseRequestInputProvider | Unset
        if isinstance(_provider, Unset):
            provider = UNSET
        else:
            provider = check_convert_purchase_request_input_provider(_provider)

        _payer_accounts = d.pop("payerAccounts", UNSET)
        payer_accounts: list[PayerAccountRefInput] | Unset = UNSET
        if _payer_accounts is not UNSET:
            payer_accounts = []
            for payer_accounts_item_data in _payer_accounts:
                payer_accounts_item = PayerAccountRefInput.from_dict(
                    payer_accounts_item_data
                )

                payer_accounts.append(payer_accounts_item)

        _bill_to_party = d.pop("billToParty", UNSET)
        bill_to_party: BillToPartyInput | Unset
        if isinstance(_bill_to_party, Unset):
            bill_to_party = UNSET
        else:
            bill_to_party = BillToPartyInput.from_dict(_bill_to_party)

        bill_to = d.pop("billTo", UNSET)

        cost_center = d.pop("costCenter", UNSET)

        gl_code = d.pop("glCode", UNSET)

        budget_owner = d.pop("budgetOwner", UNSET)

        blanket = d.pop("blanket", UNSET)

        expected_monthly = d.pop("expectedMonthly", UNSET)

        buyer_name = d.pop("buyerName", UNSET)

        supplier_site = d.pop("supplierSite", UNSET)

        supplier_contact_email = d.pop("supplierContactEmail", UNSET)

        notes = d.pop("notes", UNSET)

        contract_id = d.pop("contractId", UNSET)

        quote_import_id = d.pop("quoteImportId", UNSET)

        sow_import_id = d.pop("sowImportId", UNSET)

        draft = d.pop("draft", UNSET)

        _line_items = d.pop("lineItems", UNSET)
        line_items: list[LineItemInput] | Unset = UNSET
        if _line_items is not UNSET:
            line_items = []
            for line_items_item_data in _line_items:
                line_items_item = LineItemInput.from_dict(line_items_item_data)

                line_items.append(line_items_item)

        convert_purchase_request_input = cls(
            po_number=po_number,
            supplier=supplier,
            matching=matching,
            receiver_employee_key=receiver_employee_key,
            supplier_region_id=supplier_region_id,
            supplier_connection_id=supplier_connection_id,
            currency=currency,
            provider=provider,
            payer_accounts=payer_accounts,
            bill_to_party=bill_to_party,
            bill_to=bill_to,
            cost_center=cost_center,
            gl_code=gl_code,
            budget_owner=budget_owner,
            blanket=blanket,
            expected_monthly=expected_monthly,
            buyer_name=buyer_name,
            supplier_site=supplier_site,
            supplier_contact_email=supplier_contact_email,
            notes=notes,
            contract_id=contract_id,
            quote_import_id=quote_import_id,
            sow_import_id=sow_import_id,
            draft=draft,
            line_items=line_items,
        )

        convert_purchase_request_input.additional_properties = d
        return convert_purchase_request_input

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
