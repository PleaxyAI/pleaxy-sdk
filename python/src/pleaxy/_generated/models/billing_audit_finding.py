from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.billing_audit_finding_code import (
    BillingAuditFindingCode,
    check_billing_audit_finding_code,
)
from ..models.billing_audit_finding_kind import (
    BillingAuditFindingKind,
    check_billing_audit_finding_kind,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.billing_audit_finding_discount import BillingAuditFindingDiscount
    from ..models.billing_audit_finding_duplicate_of import (
        BillingAuditFindingDuplicateOf,
    )
    from ..models.billing_audit_finding_fixed_discount import (
        BillingAuditFindingFixedDiscount,
    )
    from ..models.billing_audit_finding_shortfall_charge import (
        BillingAuditFindingShortfallCharge,
    )
    from ..models.billing_audit_finding_tier_lines_item import (
        BillingAuditFindingTierLinesItem,
    )
    from ..models.server_message_params import ServerMessageParams


T = TypeVar("T", bound="BillingAuditFinding")


@_attrs_define
class BillingAuditFinding:
    """
    Attributes:
        invoice_id (Union[Unset, str]):
        invoice_number (Union[Unset, str]):
        supplier (Union[Unset, str]):
        invoice_date (Union[Unset, str]):
        code (Union[Unset, BillingAuditFindingCode]):
        kind (Union[Unset, BillingAuditFindingKind]):
        amount (Union[Unset, float]):
        own_amount (Union[Unset, float]):
        invoice_line (Union[Unset, float]):
        line_description (Union[Unset, str]):
        allowed (Union[Unset, float]):
        billed (Union[Unset, float]):
        contract_id (Union[Unset, str]):
        contract_title (Union[Unset, str]):
        message (Union[Unset, str]):
        message_id (Union[Unset, str]):
        params (Union[Unset, ServerMessageParams]):
        usage_amount (Union[Unset, float]):
        duplicate_of (Union[Unset, BillingAuditFindingDuplicateOf]):
        discount (Union[Unset, BillingAuditFindingDiscount]):
        shortfall_charge (Union[Unset, BillingAuditFindingShortfallCharge]):
        tier_lines (Union[Unset, List['BillingAuditFindingTierLinesItem']]):
        fixed_discount (Union[Unset, BillingAuditFindingFixedDiscount]):
    """

    invoice_id: Union[Unset, str] = UNSET
    invoice_number: Union[Unset, str] = UNSET
    supplier: Union[Unset, str] = UNSET
    invoice_date: Union[Unset, str] = UNSET
    code: Union[Unset, BillingAuditFindingCode] = UNSET
    kind: Union[Unset, BillingAuditFindingKind] = UNSET
    amount: Union[Unset, float] = UNSET
    own_amount: Union[Unset, float] = UNSET
    invoice_line: Union[Unset, float] = UNSET
    line_description: Union[Unset, str] = UNSET
    allowed: Union[Unset, float] = UNSET
    billed: Union[Unset, float] = UNSET
    contract_id: Union[Unset, str] = UNSET
    contract_title: Union[Unset, str] = UNSET
    message: Union[Unset, str] = UNSET
    message_id: Union[Unset, str] = UNSET
    params: Union[Unset, "ServerMessageParams"] = UNSET
    usage_amount: Union[Unset, float] = UNSET
    duplicate_of: Union[Unset, "BillingAuditFindingDuplicateOf"] = UNSET
    discount: Union[Unset, "BillingAuditFindingDiscount"] = UNSET
    shortfall_charge: Union[Unset, "BillingAuditFindingShortfallCharge"] = UNSET
    tier_lines: Union[Unset, List["BillingAuditFindingTierLinesItem"]] = UNSET
    fixed_discount: Union[Unset, "BillingAuditFindingFixedDiscount"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        invoice_id = self.invoice_id

        invoice_number = self.invoice_number

        supplier = self.supplier

        invoice_date = self.invoice_date

        code: Union[Unset, str] = UNSET
        if not isinstance(self.code, Unset):
            code = self.code

        kind: Union[Unset, str] = UNSET
        if not isinstance(self.kind, Unset):
            kind = self.kind

        amount = self.amount

        own_amount = self.own_amount

        invoice_line = self.invoice_line

        line_description = self.line_description

        allowed = self.allowed

        billed = self.billed

        contract_id = self.contract_id

        contract_title = self.contract_title

        message = self.message

        message_id = self.message_id

        params: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.params, Unset):
            params = self.params.to_dict()

        usage_amount = self.usage_amount

        duplicate_of: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.duplicate_of, Unset):
            duplicate_of = self.duplicate_of.to_dict()

        discount: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.discount, Unset):
            discount = self.discount.to_dict()

        shortfall_charge: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.shortfall_charge, Unset):
            shortfall_charge = self.shortfall_charge.to_dict()

        tier_lines: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.tier_lines, Unset):
            tier_lines = []
            for tier_lines_item_data in self.tier_lines:
                tier_lines_item = tier_lines_item_data.to_dict()
                tier_lines.append(tier_lines_item)

        fixed_discount: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.fixed_discount, Unset):
            fixed_discount = self.fixed_discount.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if invoice_id is not UNSET:
            field_dict["invoiceId"] = invoice_id
        if invoice_number is not UNSET:
            field_dict["invoiceNumber"] = invoice_number
        if supplier is not UNSET:
            field_dict["supplier"] = supplier
        if invoice_date is not UNSET:
            field_dict["invoiceDate"] = invoice_date
        if code is not UNSET:
            field_dict["code"] = code
        if kind is not UNSET:
            field_dict["kind"] = kind
        if amount is not UNSET:
            field_dict["amount"] = amount
        if own_amount is not UNSET:
            field_dict["ownAmount"] = own_amount
        if invoice_line is not UNSET:
            field_dict["invoiceLine"] = invoice_line
        if line_description is not UNSET:
            field_dict["lineDescription"] = line_description
        if allowed is not UNSET:
            field_dict["allowed"] = allowed
        if billed is not UNSET:
            field_dict["billed"] = billed
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if contract_title is not UNSET:
            field_dict["contractTitle"] = contract_title
        if message is not UNSET:
            field_dict["message"] = message
        if message_id is not UNSET:
            field_dict["messageId"] = message_id
        if params is not UNSET:
            field_dict["params"] = params
        if usage_amount is not UNSET:
            field_dict["usageAmount"] = usage_amount
        if duplicate_of is not UNSET:
            field_dict["duplicateOf"] = duplicate_of
        if discount is not UNSET:
            field_dict["discount"] = discount
        if shortfall_charge is not UNSET:
            field_dict["shortfallCharge"] = shortfall_charge
        if tier_lines is not UNSET:
            field_dict["tierLines"] = tier_lines
        if fixed_discount is not UNSET:
            field_dict["fixedDiscount"] = fixed_discount

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.billing_audit_finding_discount import BillingAuditFindingDiscount
        from ..models.billing_audit_finding_duplicate_of import (
            BillingAuditFindingDuplicateOf,
        )
        from ..models.billing_audit_finding_fixed_discount import (
            BillingAuditFindingFixedDiscount,
        )
        from ..models.billing_audit_finding_shortfall_charge import (
            BillingAuditFindingShortfallCharge,
        )
        from ..models.billing_audit_finding_tier_lines_item import (
            BillingAuditFindingTierLinesItem,
        )
        from ..models.server_message_params import ServerMessageParams

        d = src_dict.copy()
        invoice_id = d.pop("invoiceId", UNSET)

        invoice_number = d.pop("invoiceNumber", UNSET)

        supplier = d.pop("supplier", UNSET)

        invoice_date = d.pop("invoiceDate", UNSET)

        _code = d.pop("code", UNSET)
        code: Union[Unset, BillingAuditFindingCode]
        if isinstance(_code, Unset):
            code = UNSET
        else:
            code = check_billing_audit_finding_code(_code)

        _kind = d.pop("kind", UNSET)
        kind: Union[Unset, BillingAuditFindingKind]
        if isinstance(_kind, Unset):
            kind = UNSET
        else:
            kind = check_billing_audit_finding_kind(_kind)

        amount = d.pop("amount", UNSET)

        own_amount = d.pop("ownAmount", UNSET)

        invoice_line = d.pop("invoiceLine", UNSET)

        line_description = d.pop("lineDescription", UNSET)

        allowed = d.pop("allowed", UNSET)

        billed = d.pop("billed", UNSET)

        contract_id = d.pop("contractId", UNSET)

        contract_title = d.pop("contractTitle", UNSET)

        message = d.pop("message", UNSET)

        message_id = d.pop("messageId", UNSET)

        _params = d.pop("params", UNSET)
        params: Union[Unset, ServerMessageParams]
        if isinstance(_params, Unset):
            params = UNSET
        else:
            params = ServerMessageParams.from_dict(_params)

        usage_amount = d.pop("usageAmount", UNSET)

        _duplicate_of = d.pop("duplicateOf", UNSET)
        duplicate_of: Union[Unset, BillingAuditFindingDuplicateOf]
        if isinstance(_duplicate_of, Unset):
            duplicate_of = UNSET
        else:
            duplicate_of = BillingAuditFindingDuplicateOf.from_dict(_duplicate_of)

        _discount = d.pop("discount", UNSET)
        discount: Union[Unset, BillingAuditFindingDiscount]
        if isinstance(_discount, Unset):
            discount = UNSET
        else:
            discount = BillingAuditFindingDiscount.from_dict(_discount)

        _shortfall_charge = d.pop("shortfallCharge", UNSET)
        shortfall_charge: Union[Unset, BillingAuditFindingShortfallCharge]
        if isinstance(_shortfall_charge, Unset):
            shortfall_charge = UNSET
        else:
            shortfall_charge = BillingAuditFindingShortfallCharge.from_dict(
                _shortfall_charge
            )

        tier_lines = []
        _tier_lines = d.pop("tierLines", UNSET)
        for tier_lines_item_data in _tier_lines or []:
            tier_lines_item = BillingAuditFindingTierLinesItem.from_dict(
                tier_lines_item_data
            )

            tier_lines.append(tier_lines_item)

        _fixed_discount = d.pop("fixedDiscount", UNSET)
        fixed_discount: Union[Unset, BillingAuditFindingFixedDiscount]
        if isinstance(_fixed_discount, Unset):
            fixed_discount = UNSET
        else:
            fixed_discount = BillingAuditFindingFixedDiscount.from_dict(_fixed_discount)

        billing_audit_finding = cls(
            invoice_id=invoice_id,
            invoice_number=invoice_number,
            supplier=supplier,
            invoice_date=invoice_date,
            code=code,
            kind=kind,
            amount=amount,
            own_amount=own_amount,
            invoice_line=invoice_line,
            line_description=line_description,
            allowed=allowed,
            billed=billed,
            contract_id=contract_id,
            contract_title=contract_title,
            message=message,
            message_id=message_id,
            params=params,
            usage_amount=usage_amount,
            duplicate_of=duplicate_of,
            discount=discount,
            shortfall_charge=shortfall_charge,
            tier_lines=tier_lines,
            fixed_discount=fixed_discount,
        )

        billing_audit_finding.additional_properties = d
        return billing_audit_finding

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
