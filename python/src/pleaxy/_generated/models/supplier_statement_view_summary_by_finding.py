from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.supplier_statement_view_summary_by_finding_amount_differs import (
        SupplierStatementViewSummaryByFindingAmountDiffers,
    )
    from ..models.supplier_statement_view_summary_by_finding_credit_amount_differs import (
        SupplierStatementViewSummaryByFindingCreditAmountDiffers,
    )
    from ..models.supplier_statement_view_summary_by_finding_credit_matched import (
        SupplierStatementViewSummaryByFindingCreditMatched,
    )
    from ..models.supplier_statement_view_summary_by_finding_credit_missing import (
        SupplierStatementViewSummaryByFindingCreditMissing,
    )
    from ..models.supplier_statement_view_summary_by_finding_credit_not_on_statement import (
        SupplierStatementViewSummaryByFindingCreditNotOnStatement,
    )
    from ..models.supplier_statement_view_summary_by_finding_currency_differs import (
        SupplierStatementViewSummaryByFindingCurrencyDiffers,
    )
    from ..models.supplier_statement_view_summary_by_finding_duplicate_line import (
        SupplierStatementViewSummaryByFindingDuplicateLine,
    )
    from ..models.supplier_statement_view_summary_by_finding_matched import (
        SupplierStatementViewSummaryByFindingMatched,
    )
    from ..models.supplier_statement_view_summary_by_finding_missing import (
        SupplierStatementViewSummaryByFindingMissing,
    )
    from ..models.supplier_statement_view_summary_by_finding_not_on_statement import (
        SupplierStatementViewSummaryByFindingNotOnStatement,
    )
    from ..models.supplier_statement_view_summary_by_finding_not_payable import (
        SupplierStatementViewSummaryByFindingNotPayable,
    )
    from ..models.supplier_statement_view_summary_by_finding_number_differs import (
        SupplierStatementViewSummaryByFindingNumberDiffers,
    )
    from ..models.supplier_statement_view_summary_by_finding_paid_here import (
        SupplierStatementViewSummaryByFindingPaidHere,
    )
    from ..models.supplier_statement_view_summary_by_finding_paid_since import (
        SupplierStatementViewSummaryByFindingPaidSince,
    )
    from ..models.supplier_statement_view_summary_by_finding_payment_matched import (
        SupplierStatementViewSummaryByFindingPaymentMatched,
    )
    from ..models.supplier_statement_view_summary_by_finding_payment_not_on_statement import (
        SupplierStatementViewSummaryByFindingPaymentNotOnStatement,
    )
    from ..models.supplier_statement_view_summary_by_finding_payment_unknown import (
        SupplierStatementViewSummaryByFindingPaymentUnknown,
    )


T = TypeVar("T", bound="SupplierStatementViewSummaryByFinding")


@_attrs_define
class SupplierStatementViewSummaryByFinding:
    """
    Attributes:
        missing (Union[Unset, SupplierStatementViewSummaryByFindingMissing]):
        matched (Union[Unset, SupplierStatementViewSummaryByFindingMatched]):
        amount_differs (Union[Unset, SupplierStatementViewSummaryByFindingAmountDiffers]):
        paid_since (Union[Unset, SupplierStatementViewSummaryByFindingPaidSince]):
        paid_here (Union[Unset, SupplierStatementViewSummaryByFindingPaidHere]):
        number_differs (Union[Unset, SupplierStatementViewSummaryByFindingNumberDiffers]):
        not_payable (Union[Unset, SupplierStatementViewSummaryByFindingNotPayable]):
        currency_differs (Union[Unset, SupplierStatementViewSummaryByFindingCurrencyDiffers]):
        duplicate_line (Union[Unset, SupplierStatementViewSummaryByFindingDuplicateLine]):
        credit_matched (Union[Unset, SupplierStatementViewSummaryByFindingCreditMatched]):
        credit_amount_differs (Union[Unset, SupplierStatementViewSummaryByFindingCreditAmountDiffers]):
        credit_missing (Union[Unset, SupplierStatementViewSummaryByFindingCreditMissing]):
        payment_matched (Union[Unset, SupplierStatementViewSummaryByFindingPaymentMatched]):
        payment_unknown (Union[Unset, SupplierStatementViewSummaryByFindingPaymentUnknown]):
        not_on_statement (Union[Unset, SupplierStatementViewSummaryByFindingNotOnStatement]):
        credit_not_on_statement (Union[Unset, SupplierStatementViewSummaryByFindingCreditNotOnStatement]):
        payment_not_on_statement (Union[Unset, SupplierStatementViewSummaryByFindingPaymentNotOnStatement]):
    """

    missing: Union[Unset, "SupplierStatementViewSummaryByFindingMissing"] = UNSET
    matched: Union[Unset, "SupplierStatementViewSummaryByFindingMatched"] = UNSET
    amount_differs: Union[
        Unset, "SupplierStatementViewSummaryByFindingAmountDiffers"
    ] = UNSET
    paid_since: Union[Unset, "SupplierStatementViewSummaryByFindingPaidSince"] = UNSET
    paid_here: Union[Unset, "SupplierStatementViewSummaryByFindingPaidHere"] = UNSET
    number_differs: Union[
        Unset, "SupplierStatementViewSummaryByFindingNumberDiffers"
    ] = UNSET
    not_payable: Union[Unset, "SupplierStatementViewSummaryByFindingNotPayable"] = UNSET
    currency_differs: Union[
        Unset, "SupplierStatementViewSummaryByFindingCurrencyDiffers"
    ] = UNSET
    duplicate_line: Union[
        Unset, "SupplierStatementViewSummaryByFindingDuplicateLine"
    ] = UNSET
    credit_matched: Union[
        Unset, "SupplierStatementViewSummaryByFindingCreditMatched"
    ] = UNSET
    credit_amount_differs: Union[
        Unset, "SupplierStatementViewSummaryByFindingCreditAmountDiffers"
    ] = UNSET
    credit_missing: Union[
        Unset, "SupplierStatementViewSummaryByFindingCreditMissing"
    ] = UNSET
    payment_matched: Union[
        Unset, "SupplierStatementViewSummaryByFindingPaymentMatched"
    ] = UNSET
    payment_unknown: Union[
        Unset, "SupplierStatementViewSummaryByFindingPaymentUnknown"
    ] = UNSET
    not_on_statement: Union[
        Unset, "SupplierStatementViewSummaryByFindingNotOnStatement"
    ] = UNSET
    credit_not_on_statement: Union[
        Unset, "SupplierStatementViewSummaryByFindingCreditNotOnStatement"
    ] = UNSET
    payment_not_on_statement: Union[
        Unset, "SupplierStatementViewSummaryByFindingPaymentNotOnStatement"
    ] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        missing: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.missing, Unset):
            missing = self.missing.to_dict()

        matched: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.matched, Unset):
            matched = self.matched.to_dict()

        amount_differs: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.amount_differs, Unset):
            amount_differs = self.amount_differs.to_dict()

        paid_since: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.paid_since, Unset):
            paid_since = self.paid_since.to_dict()

        paid_here: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.paid_here, Unset):
            paid_here = self.paid_here.to_dict()

        number_differs: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.number_differs, Unset):
            number_differs = self.number_differs.to_dict()

        not_payable: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.not_payable, Unset):
            not_payable = self.not_payable.to_dict()

        currency_differs: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.currency_differs, Unset):
            currency_differs = self.currency_differs.to_dict()

        duplicate_line: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.duplicate_line, Unset):
            duplicate_line = self.duplicate_line.to_dict()

        credit_matched: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.credit_matched, Unset):
            credit_matched = self.credit_matched.to_dict()

        credit_amount_differs: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.credit_amount_differs, Unset):
            credit_amount_differs = self.credit_amount_differs.to_dict()

        credit_missing: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.credit_missing, Unset):
            credit_missing = self.credit_missing.to_dict()

        payment_matched: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.payment_matched, Unset):
            payment_matched = self.payment_matched.to_dict()

        payment_unknown: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.payment_unknown, Unset):
            payment_unknown = self.payment_unknown.to_dict()

        not_on_statement: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.not_on_statement, Unset):
            not_on_statement = self.not_on_statement.to_dict()

        credit_not_on_statement: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.credit_not_on_statement, Unset):
            credit_not_on_statement = self.credit_not_on_statement.to_dict()

        payment_not_on_statement: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.payment_not_on_statement, Unset):
            payment_not_on_statement = self.payment_not_on_statement.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if missing is not UNSET:
            field_dict["missing"] = missing
        if matched is not UNSET:
            field_dict["matched"] = matched
        if amount_differs is not UNSET:
            field_dict["amount_differs"] = amount_differs
        if paid_since is not UNSET:
            field_dict["paid_since"] = paid_since
        if paid_here is not UNSET:
            field_dict["paid_here"] = paid_here
        if number_differs is not UNSET:
            field_dict["number_differs"] = number_differs
        if not_payable is not UNSET:
            field_dict["not_payable"] = not_payable
        if currency_differs is not UNSET:
            field_dict["currency_differs"] = currency_differs
        if duplicate_line is not UNSET:
            field_dict["duplicate_line"] = duplicate_line
        if credit_matched is not UNSET:
            field_dict["credit_matched"] = credit_matched
        if credit_amount_differs is not UNSET:
            field_dict["credit_amount_differs"] = credit_amount_differs
        if credit_missing is not UNSET:
            field_dict["credit_missing"] = credit_missing
        if payment_matched is not UNSET:
            field_dict["payment_matched"] = payment_matched
        if payment_unknown is not UNSET:
            field_dict["payment_unknown"] = payment_unknown
        if not_on_statement is not UNSET:
            field_dict["not_on_statement"] = not_on_statement
        if credit_not_on_statement is not UNSET:
            field_dict["credit_not_on_statement"] = credit_not_on_statement
        if payment_not_on_statement is not UNSET:
            field_dict["payment_not_on_statement"] = payment_not_on_statement

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.supplier_statement_view_summary_by_finding_amount_differs import (
            SupplierStatementViewSummaryByFindingAmountDiffers,
        )
        from ..models.supplier_statement_view_summary_by_finding_credit_amount_differs import (
            SupplierStatementViewSummaryByFindingCreditAmountDiffers,
        )
        from ..models.supplier_statement_view_summary_by_finding_credit_matched import (
            SupplierStatementViewSummaryByFindingCreditMatched,
        )
        from ..models.supplier_statement_view_summary_by_finding_credit_missing import (
            SupplierStatementViewSummaryByFindingCreditMissing,
        )
        from ..models.supplier_statement_view_summary_by_finding_credit_not_on_statement import (
            SupplierStatementViewSummaryByFindingCreditNotOnStatement,
        )
        from ..models.supplier_statement_view_summary_by_finding_currency_differs import (
            SupplierStatementViewSummaryByFindingCurrencyDiffers,
        )
        from ..models.supplier_statement_view_summary_by_finding_duplicate_line import (
            SupplierStatementViewSummaryByFindingDuplicateLine,
        )
        from ..models.supplier_statement_view_summary_by_finding_matched import (
            SupplierStatementViewSummaryByFindingMatched,
        )
        from ..models.supplier_statement_view_summary_by_finding_missing import (
            SupplierStatementViewSummaryByFindingMissing,
        )
        from ..models.supplier_statement_view_summary_by_finding_not_on_statement import (
            SupplierStatementViewSummaryByFindingNotOnStatement,
        )
        from ..models.supplier_statement_view_summary_by_finding_not_payable import (
            SupplierStatementViewSummaryByFindingNotPayable,
        )
        from ..models.supplier_statement_view_summary_by_finding_number_differs import (
            SupplierStatementViewSummaryByFindingNumberDiffers,
        )
        from ..models.supplier_statement_view_summary_by_finding_paid_here import (
            SupplierStatementViewSummaryByFindingPaidHere,
        )
        from ..models.supplier_statement_view_summary_by_finding_paid_since import (
            SupplierStatementViewSummaryByFindingPaidSince,
        )
        from ..models.supplier_statement_view_summary_by_finding_payment_matched import (
            SupplierStatementViewSummaryByFindingPaymentMatched,
        )
        from ..models.supplier_statement_view_summary_by_finding_payment_not_on_statement import (
            SupplierStatementViewSummaryByFindingPaymentNotOnStatement,
        )
        from ..models.supplier_statement_view_summary_by_finding_payment_unknown import (
            SupplierStatementViewSummaryByFindingPaymentUnknown,
        )

        d = src_dict.copy()
        _missing = d.pop("missing", UNSET)
        missing: Union[Unset, SupplierStatementViewSummaryByFindingMissing]
        if isinstance(_missing, Unset):
            missing = UNSET
        else:
            missing = SupplierStatementViewSummaryByFindingMissing.from_dict(_missing)

        _matched = d.pop("matched", UNSET)
        matched: Union[Unset, SupplierStatementViewSummaryByFindingMatched]
        if isinstance(_matched, Unset):
            matched = UNSET
        else:
            matched = SupplierStatementViewSummaryByFindingMatched.from_dict(_matched)

        _amount_differs = d.pop("amount_differs", UNSET)
        amount_differs: Union[Unset, SupplierStatementViewSummaryByFindingAmountDiffers]
        if isinstance(_amount_differs, Unset):
            amount_differs = UNSET
        else:
            amount_differs = (
                SupplierStatementViewSummaryByFindingAmountDiffers.from_dict(
                    _amount_differs
                )
            )

        _paid_since = d.pop("paid_since", UNSET)
        paid_since: Union[Unset, SupplierStatementViewSummaryByFindingPaidSince]
        if isinstance(_paid_since, Unset):
            paid_since = UNSET
        else:
            paid_since = SupplierStatementViewSummaryByFindingPaidSince.from_dict(
                _paid_since
            )

        _paid_here = d.pop("paid_here", UNSET)
        paid_here: Union[Unset, SupplierStatementViewSummaryByFindingPaidHere]
        if isinstance(_paid_here, Unset):
            paid_here = UNSET
        else:
            paid_here = SupplierStatementViewSummaryByFindingPaidHere.from_dict(
                _paid_here
            )

        _number_differs = d.pop("number_differs", UNSET)
        number_differs: Union[Unset, SupplierStatementViewSummaryByFindingNumberDiffers]
        if isinstance(_number_differs, Unset):
            number_differs = UNSET
        else:
            number_differs = (
                SupplierStatementViewSummaryByFindingNumberDiffers.from_dict(
                    _number_differs
                )
            )

        _not_payable = d.pop("not_payable", UNSET)
        not_payable: Union[Unset, SupplierStatementViewSummaryByFindingNotPayable]
        if isinstance(_not_payable, Unset):
            not_payable = UNSET
        else:
            not_payable = SupplierStatementViewSummaryByFindingNotPayable.from_dict(
                _not_payable
            )

        _currency_differs = d.pop("currency_differs", UNSET)
        currency_differs: Union[
            Unset, SupplierStatementViewSummaryByFindingCurrencyDiffers
        ]
        if isinstance(_currency_differs, Unset):
            currency_differs = UNSET
        else:
            currency_differs = (
                SupplierStatementViewSummaryByFindingCurrencyDiffers.from_dict(
                    _currency_differs
                )
            )

        _duplicate_line = d.pop("duplicate_line", UNSET)
        duplicate_line: Union[Unset, SupplierStatementViewSummaryByFindingDuplicateLine]
        if isinstance(_duplicate_line, Unset):
            duplicate_line = UNSET
        else:
            duplicate_line = (
                SupplierStatementViewSummaryByFindingDuplicateLine.from_dict(
                    _duplicate_line
                )
            )

        _credit_matched = d.pop("credit_matched", UNSET)
        credit_matched: Union[Unset, SupplierStatementViewSummaryByFindingCreditMatched]
        if isinstance(_credit_matched, Unset):
            credit_matched = UNSET
        else:
            credit_matched = (
                SupplierStatementViewSummaryByFindingCreditMatched.from_dict(
                    _credit_matched
                )
            )

        _credit_amount_differs = d.pop("credit_amount_differs", UNSET)
        credit_amount_differs: Union[
            Unset, SupplierStatementViewSummaryByFindingCreditAmountDiffers
        ]
        if isinstance(_credit_amount_differs, Unset):
            credit_amount_differs = UNSET
        else:
            credit_amount_differs = (
                SupplierStatementViewSummaryByFindingCreditAmountDiffers.from_dict(
                    _credit_amount_differs
                )
            )

        _credit_missing = d.pop("credit_missing", UNSET)
        credit_missing: Union[Unset, SupplierStatementViewSummaryByFindingCreditMissing]
        if isinstance(_credit_missing, Unset):
            credit_missing = UNSET
        else:
            credit_missing = (
                SupplierStatementViewSummaryByFindingCreditMissing.from_dict(
                    _credit_missing
                )
            )

        _payment_matched = d.pop("payment_matched", UNSET)
        payment_matched: Union[
            Unset, SupplierStatementViewSummaryByFindingPaymentMatched
        ]
        if isinstance(_payment_matched, Unset):
            payment_matched = UNSET
        else:
            payment_matched = (
                SupplierStatementViewSummaryByFindingPaymentMatched.from_dict(
                    _payment_matched
                )
            )

        _payment_unknown = d.pop("payment_unknown", UNSET)
        payment_unknown: Union[
            Unset, SupplierStatementViewSummaryByFindingPaymentUnknown
        ]
        if isinstance(_payment_unknown, Unset):
            payment_unknown = UNSET
        else:
            payment_unknown = (
                SupplierStatementViewSummaryByFindingPaymentUnknown.from_dict(
                    _payment_unknown
                )
            )

        _not_on_statement = d.pop("not_on_statement", UNSET)
        not_on_statement: Union[
            Unset, SupplierStatementViewSummaryByFindingNotOnStatement
        ]
        if isinstance(_not_on_statement, Unset):
            not_on_statement = UNSET
        else:
            not_on_statement = (
                SupplierStatementViewSummaryByFindingNotOnStatement.from_dict(
                    _not_on_statement
                )
            )

        _credit_not_on_statement = d.pop("credit_not_on_statement", UNSET)
        credit_not_on_statement: Union[
            Unset, SupplierStatementViewSummaryByFindingCreditNotOnStatement
        ]
        if isinstance(_credit_not_on_statement, Unset):
            credit_not_on_statement = UNSET
        else:
            credit_not_on_statement = (
                SupplierStatementViewSummaryByFindingCreditNotOnStatement.from_dict(
                    _credit_not_on_statement
                )
            )

        _payment_not_on_statement = d.pop("payment_not_on_statement", UNSET)
        payment_not_on_statement: Union[
            Unset, SupplierStatementViewSummaryByFindingPaymentNotOnStatement
        ]
        if isinstance(_payment_not_on_statement, Unset):
            payment_not_on_statement = UNSET
        else:
            payment_not_on_statement = (
                SupplierStatementViewSummaryByFindingPaymentNotOnStatement.from_dict(
                    _payment_not_on_statement
                )
            )

        supplier_statement_view_summary_by_finding = cls(
            missing=missing,
            matched=matched,
            amount_differs=amount_differs,
            paid_since=paid_since,
            paid_here=paid_here,
            number_differs=number_differs,
            not_payable=not_payable,
            currency_differs=currency_differs,
            duplicate_line=duplicate_line,
            credit_matched=credit_matched,
            credit_amount_differs=credit_amount_differs,
            credit_missing=credit_missing,
            payment_matched=payment_matched,
            payment_unknown=payment_unknown,
            not_on_statement=not_on_statement,
            credit_not_on_statement=credit_not_on_statement,
            payment_not_on_statement=payment_not_on_statement,
        )

        supplier_statement_view_summary_by_finding.additional_properties = d
        return supplier_statement_view_summary_by_finding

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
