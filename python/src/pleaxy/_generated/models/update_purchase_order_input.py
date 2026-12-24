from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.bill_to_party_input import BillToPartyInput
    from ..models.line_item_input import LineItemInput


T = TypeVar("T", bound="UpdatePurchaseOrderInput")


@_attrs_define
class UpdatePurchaseOrderInput:
    """
    Attributes:
        currency (str | Unset): Drafts only, sent with lineItems: the currency the order is priced in. To a supplier
            with an account, one it prices in; otherwise any ISO 4217 code. A submitted PO keeps its currency.
        line_items (list[LineItemInput] | Unset): Replaces the PO's whole line-item set and recalculates its amount. The
            approval chain is rebuilt from scratch, discarding any sign-offs already collected.
        bill_to_party (BillToPartyInput | Unset):
        bill_to (str | Unset): Use `billToParty`. A one-line bill-to address for the buyer's company, kept as typed; an
            empty string copies the company profile's. Ignored when `billToParty` is sent.
        cost_center (str | Unset): The cost center: when the workspace keeps a cost center list, a code or name on it
            (stored as the list's code; a closed one is refused); otherwise free text. An empty string clears it.
        gl_code (str | Unset): The GL account (spend category) the order books to, when it isn't its cost center's.
            Approval steps can route by it. An empty string clears it.
        delivery_address_id (str | Unset): Drafts only: the workspace delivery address an online store order ships to,
            copied onto the order at submit. An empty string goes back to the workspace default.
        budget_owner (str | Unset):
        blanket (bool | Unset): Mark a draft a blanket order (billed as used, up to its amount), or not. Only while it
            is a draft.
        expected_monthly (float | None | Unset): A blanket or cloud order's expected billing each month, in its
            currency; null takes it off.
        buyer_name (str | Unset):
        notes (str | Unset):
        contract_id (None | str | Unset): The contract this order falls under - one of this workspace's, active, with
            the order's supplier (400 otherwise); `null` removes it. Bookkeeping: never re-triggers approval.
        quote_import_id (None | str | Unset): The quote import holding the supplier's quote this order is raised from;
            replaces the one attached, and `null` removes it. Bookkeeping, like `notes`.
        sow_import_id (None | str | Unset): The quote import holding the statement of work this order is for; replaces
            the one attached, and `null` removes it. Bookkeeping, like `notes`.
    """

    currency: str | Unset = UNSET
    line_items: list[LineItemInput] | Unset = UNSET
    bill_to_party: BillToPartyInput | Unset = UNSET
    bill_to: str | Unset = UNSET
    cost_center: str | Unset = UNSET
    gl_code: str | Unset = UNSET
    delivery_address_id: str | Unset = UNSET
    budget_owner: str | Unset = UNSET
    blanket: bool | Unset = UNSET
    expected_monthly: float | None | Unset = UNSET
    buyer_name: str | Unset = UNSET
    notes: str | Unset = UNSET
    contract_id: None | str | Unset = UNSET
    quote_import_id: None | str | Unset = UNSET
    sow_import_id: None | str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        currency = self.currency

        line_items: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.line_items, Unset):
            line_items = []
            for line_items_item_data in self.line_items:
                line_items_item = line_items_item_data.to_dict()
                line_items.append(line_items_item)

        bill_to_party: dict[str, Any] | Unset = UNSET
        if not isinstance(self.bill_to_party, Unset):
            bill_to_party = self.bill_to_party.to_dict()

        bill_to = self.bill_to

        cost_center = self.cost_center

        gl_code = self.gl_code

        delivery_address_id = self.delivery_address_id

        budget_owner = self.budget_owner

        blanket = self.blanket

        expected_monthly: float | None | Unset
        if isinstance(self.expected_monthly, Unset):
            expected_monthly = UNSET
        else:
            expected_monthly = self.expected_monthly

        buyer_name = self.buyer_name

        notes = self.notes

        contract_id: None | str | Unset
        if isinstance(self.contract_id, Unset):
            contract_id = UNSET
        else:
            contract_id = self.contract_id

        quote_import_id: None | str | Unset
        if isinstance(self.quote_import_id, Unset):
            quote_import_id = UNSET
        else:
            quote_import_id = self.quote_import_id

        sow_import_id: None | str | Unset
        if isinstance(self.sow_import_id, Unset):
            sow_import_id = UNSET
        else:
            sow_import_id = self.sow_import_id

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if currency is not UNSET:
            field_dict["currency"] = currency
        if line_items is not UNSET:
            field_dict["lineItems"] = line_items
        if bill_to_party is not UNSET:
            field_dict["billToParty"] = bill_to_party
        if bill_to is not UNSET:
            field_dict["billTo"] = bill_to
        if cost_center is not UNSET:
            field_dict["costCenter"] = cost_center
        if gl_code is not UNSET:
            field_dict["glCode"] = gl_code
        if delivery_address_id is not UNSET:
            field_dict["deliveryAddressId"] = delivery_address_id
        if budget_owner is not UNSET:
            field_dict["budgetOwner"] = budget_owner
        if blanket is not UNSET:
            field_dict["blanket"] = blanket
        if expected_monthly is not UNSET:
            field_dict["expectedMonthly"] = expected_monthly
        if buyer_name is not UNSET:
            field_dict["buyerName"] = buyer_name
        if notes is not UNSET:
            field_dict["notes"] = notes
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if quote_import_id is not UNSET:
            field_dict["quoteImportId"] = quote_import_id
        if sow_import_id is not UNSET:
            field_dict["sowImportId"] = sow_import_id

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.bill_to_party_input import BillToPartyInput
        from ..models.line_item_input import LineItemInput

        d = dict(src_dict)
        currency = d.pop("currency", UNSET)

        _line_items = d.pop("lineItems", UNSET)
        line_items: list[LineItemInput] | Unset = UNSET
        if _line_items is not UNSET:
            line_items = []
            for line_items_item_data in _line_items:
                line_items_item = LineItemInput.from_dict(line_items_item_data)

                line_items.append(line_items_item)

        _bill_to_party = d.pop("billToParty", UNSET)
        bill_to_party: BillToPartyInput | Unset
        if isinstance(_bill_to_party, Unset):
            bill_to_party = UNSET
        else:
            bill_to_party = BillToPartyInput.from_dict(_bill_to_party)

        bill_to = d.pop("billTo", UNSET)

        cost_center = d.pop("costCenter", UNSET)

        gl_code = d.pop("glCode", UNSET)

        delivery_address_id = d.pop("deliveryAddressId", UNSET)

        budget_owner = d.pop("budgetOwner", UNSET)

        blanket = d.pop("blanket", UNSET)

        def _parse_expected_monthly(data: object) -> float | None | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(float | None | Unset, data)

        expected_monthly = _parse_expected_monthly(d.pop("expectedMonthly", UNSET))

        buyer_name = d.pop("buyerName", UNSET)

        notes = d.pop("notes", UNSET)

        def _parse_contract_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        contract_id = _parse_contract_id(d.pop("contractId", UNSET))

        def _parse_quote_import_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        quote_import_id = _parse_quote_import_id(d.pop("quoteImportId", UNSET))

        def _parse_sow_import_id(data: object) -> None | str | Unset:
            if data is None:
                return data
            if isinstance(data, Unset):
                return data
            return cast(None | str | Unset, data)

        sow_import_id = _parse_sow_import_id(d.pop("sowImportId", UNSET))

        update_purchase_order_input = cls(
            currency=currency,
            line_items=line_items,
            bill_to_party=bill_to_party,
            bill_to=bill_to,
            cost_center=cost_center,
            gl_code=gl_code,
            delivery_address_id=delivery_address_id,
            budget_owner=budget_owner,
            blanket=blanket,
            expected_monthly=expected_monthly,
            buyer_name=buyer_name,
            notes=notes,
            contract_id=contract_id,
            quote_import_id=quote_import_id,
            sow_import_id=sow_import_id,
        )

        update_purchase_order_input.additional_properties = d
        return update_purchase_order_input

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
