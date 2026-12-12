from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.supplier_statement_summary_summary_by_finding_amount_differs import (
        SupplierStatementSummarySummaryByFindingAmountDiffers,
    )
    from ..models.supplier_statement_summary_summary_by_finding_credit_amount_differs import (
        SupplierStatementSummarySummaryByFindingCreditAmountDiffers,
    )
    from ..models.supplier_statement_summary_summary_by_finding_credit_matched import (
        SupplierStatementSummarySummaryByFindingCreditMatched,
    )
    from ..models.supplier_statement_summary_summary_by_finding_credit_missing import (
        SupplierStatementSummarySummaryByFindingCreditMissing,
    )
    from ..models.supplier_statement_summary_summary_by_finding_credit_not_on_statement import (
        SupplierStatementSummarySummaryByFindingCreditNotOnStatement,
    )
    from ..models.supplier_statement_summary_summary_by_finding_currency_differs import (
        SupplierStatementSummarySummaryByFindingCurrencyDiffers,
    )
    from ..models.supplier_statement_summary_summary_by_finding_duplicate_line import (
        SupplierStatementSummarySummaryByFindingDuplicateLine,
    )
    from ..models.supplier_statement_summary_summary_by_finding_matched import (
        SupplierStatementSummarySummaryByFindingMatched,
    )
    from ..models.supplier_statement_summary_summary_by_finding_missing import (
        SupplierStatementSummarySummaryByFindingMissing,
    )
    from ..models.supplier_statement_summary_summary_by_finding_not_on_statement import (
        SupplierStatementSummarySummaryByFindingNotOnStatement,
    )
    from ..models.supplier_statement_summary_summary_by_finding_not_payable import (
        SupplierStatementSummarySummaryByFindingNotPayable,
    )
    from ..models.supplier_statement_summary_summary_by_finding_number_differs import (
        SupplierStatementSummarySummaryByFindingNumberDiffers,
    )
    from ..models.supplier_statement_summary_summary_by_finding_paid_here import (
        SupplierStatementSummarySummaryByFindingPaidHere,
    )
    from ..models.supplier_statement_summary_summary_by_finding_paid_since import (
        SupplierStatementSummarySummaryByFindingPaidSince,
    )
    from ..models.supplier_statement_summary_summary_by_finding_payment_matched import (
        SupplierStatementSummarySummaryByFindingPaymentMatched,
    )
    from ..models.supplier_statement_summary_summary_by_finding_payment_not_on_statement import (
        SupplierStatementSummarySummaryByFindingPaymentNotOnStatement,
    )
    from ..models.supplier_statement_summary_summary_by_finding_payment_unknown import (
        SupplierStatementSummarySummaryByFindingPaymentUnknown,
    )


T = TypeVar("T", bound="SupplierStatementSummarySummaryByFinding")


@_attrs_define
class SupplierStatementSummarySummaryByFinding:
    """
    Attributes:
        missing (Union[Unset, SupplierStatementSummarySummaryByFindingMissing]):
        matched (Union[Unset, SupplierStatementSummarySummaryByFindingMatched]):
        amount_differs (Union[Unset, SupplierStatementSummarySummaryByFindingAmountDiffers]):
        paid_since (Union[Unset, SupplierStatementSummarySummaryByFindingPaidSince]):
        paid_here (Union[Unset, SupplierStatementSummarySummaryByFindingPaidHere]):
        number_differs (Union[Unset, SupplierStatementSummarySummaryByFindingNumberDiffers]):
        not_payable (Union[Unset, SupplierStatementSummarySummaryByFindingNotPayable]):
        currency_differs (Union[Unset, SupplierStatementSummarySummaryByFindingCurrencyDiffers]):
        duplicate_line (Union[Unset, SupplierStatementSummarySummaryByFindingDuplicateLine]):
        credit_matched (Union[Unset, SupplierStatementSummarySummaryByFindingCreditMatched]):
        credit_amount_differs (Union[Unset, SupplierStatementSummarySummaryByFindingCreditAmountDiffers]):
        credit_missing (Union[Unset, SupplierStatementSummarySummaryByFindingCreditMissing]):
        payment_matched (Union[Unset, SupplierStatementSummarySummaryByFindingPaymentMatched]):
        payment_unknown (Union[Unset, SupplierStatementSummarySummaryByFindingPaymentUnknown]):
        not_on_statement (Union[Unset, SupplierStatementSummarySummaryByFindingNotOnStatement]):
        credit_not_on_statement (Union[Unset, SupplierStatementSummarySummaryByFindingCreditNotOnStatement]):
        payment_not_on_statement (Union[Unset, SupplierStatementSummarySummaryByFindingPaymentNotOnStatement]):
    """

    missing: Union[Unset, "SupplierStatementSummarySummaryByFindingMissing"] = UNSET
    matched: Union[Unset, "SupplierStatementSummarySummaryByFindingMatched"] = UNSET
    amount_differs: Union[
        Unset, "SupplierStatementSummarySummaryByFindingAmountDiffers"
    ] = UNSET
    paid_since: Union[Unset, "SupplierStatementSummarySummaryByFindingPaidSince"] = (
        UNSET
    )
    paid_here: Union[Unset, "SupplierStatementSummarySummaryByFindingPaidHere"] = UNSET
    number_differs: Union[
        Unset, "SupplierStatementSummarySummaryByFindingNumberDiffers"
    ] = UNSET
    not_payable: Union[Unset, "SupplierStatementSummarySummaryByFindingNotPayable"] = (
        UNSET
    )
    currency_differs: Union[
        Unset, "SupplierStatementSummarySummaryByFindingCurrencyDiffers"
    ] = UNSET
    duplicate_line: Union[
        Unset, "SupplierStatementSummarySummaryByFindingDuplicateLine"
    ] = UNSET
    credit_matched: Union[
        Unset, "SupplierStatementSummarySummaryByFindingCreditMatched"
    ] = UNSET
    credit_amount_differs: Union[
        Unset, "SupplierStatementSummarySummaryByFindingCreditAmountDiffers"
    ] = UNSET
    credit_missing: Union[
        Unset, "SupplierStatementSummarySummaryByFindingCreditMissing"
    ] = UNSET
    payment_matched: Union[
        Unset, "SupplierStatementSummarySummaryByFindingPaymentMatched"
    ] = UNSET
    payment_unknown: Union[
        Unset, "SupplierStatementSummarySummaryByFindingPaymentUnknown"
    ] = UNSET
    not_on_statement: Union[
        Unset, "SupplierStatementSummarySummaryByFindingNotOnStatement"
    ] = UNSET
    credit_not_on_statement: Union[
        Unset, "SupplierStatementSummarySummaryByFindingCreditNotOnStatement"
    ] = UNSET
    payment_not_on_statement: Union[
        Unset, "SupplierStatementSummarySummaryByFindingPaymentNotOnStatement"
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
        from ..models.supplier_statement_summary_summary_by_finding_amount_differs import (
            SupplierStatementSummarySummaryByFindingAmountDiffers,
        )
        from ..models.supplier_statement_summary_summary_by_finding_credit_amount_differs import (
            SupplierStatementSummarySummaryByFindingCreditAmountDiffers,
        )
        from ..models.supplier_statement_summary_summary_by_finding_credit_matched import (
            SupplierStatementSummarySummaryByFindingCreditMatched,
        )
        from ..models.supplier_statement_summary_summary_by_finding_credit_missing import (
            SupplierStatementSummarySummaryByFindingCreditMissing,
        )
        from ..models.supplier_statement_summary_summary_by_finding_credit_not_on_statement import (
            SupplierStatementSummarySummaryByFindingCreditNotOnStatement,
        )
        from ..models.supplier_statement_summary_summary_by_finding_currency_differs import (
            SupplierStatementSummarySummaryByFindingCurrencyDiffers,
        )
        from ..models.supplier_statement_summary_summary_by_finding_duplicate_line import (
            SupplierStatementSummarySummaryByFindingDuplicateLine,
        )
        from ..models.supplier_statement_summary_summary_by_finding_matched import (
            SupplierStatementSummarySummaryByFindingMatched,
        )
        from ..models.supplier_statement_summary_summary_by_finding_missing import (
            SupplierStatementSummarySummaryByFindingMissing,
        )
        from ..models.supplier_statement_summary_summary_by_finding_not_on_statement import (
            SupplierStatementSummarySummaryByFindingNotOnStatement,
        )
        from ..models.supplier_statement_summary_summary_by_finding_not_payable import (
            SupplierStatementSummarySummaryByFindingNotPayable,
        )
        from ..models.supplier_statement_summary_summary_by_finding_number_differs import (
            SupplierStatementSummarySummaryByFindingNumberDiffers,
        )
        from ..models.supplier_statement_summary_summary_by_finding_paid_here import (
            SupplierStatementSummarySummaryByFindingPaidHere,
        )
        from ..models.supplier_statement_summary_summary_by_finding_paid_since import (
            SupplierStatementSummarySummaryByFindingPaidSince,
        )
        from ..models.supplier_statement_summary_summary_by_finding_payment_matched import (
            SupplierStatementSummarySummaryByFindingPaymentMatched,
        )
        from ..models.supplier_statement_summary_summary_by_finding_payment_not_on_statement import (
            SupplierStatementSummarySummaryByFindingPaymentNotOnStatement,
        )
        from ..models.supplier_statement_summary_summary_by_finding_payment_unknown import (
            SupplierStatementSummarySummaryByFindingPaymentUnknown,
        )

        d = src_dict.copy()
        _missing = d.pop("missing", UNSET)
        missing: Union[Unset, SupplierStatementSummarySummaryByFindingMissing]
        if isinstance(_missing, Unset):
            missing = UNSET
        else:
            missing = SupplierStatementSummarySummaryByFindingMissing.from_dict(
                _missing
            )

        _matched = d.pop("matched", UNSET)
        matched: Union[Unset, SupplierStatementSummarySummaryByFindingMatched]
        if isinstance(_matched, Unset):
            matched = UNSET
        else:
            matched = SupplierStatementSummarySummaryByFindingMatched.from_dict(
                _matched
            )

        _amount_differs = d.pop("amount_differs", UNSET)
        amount_differs: Union[
            Unset, SupplierStatementSummarySummaryByFindingAmountDiffers
        ]
        if isinstance(_amount_differs, Unset):
            amount_differs = UNSET
        else:
            amount_differs = (
                SupplierStatementSummarySummaryByFindingAmountDiffers.from_dict(
                    _amount_differs
                )
            )

        _paid_since = d.pop("paid_since", UNSET)
        paid_since: Union[Unset, SupplierStatementSummarySummaryByFindingPaidSince]
        if isinstance(_paid_since, Unset):
            paid_since = UNSET
        else:
            paid_since = SupplierStatementSummarySummaryByFindingPaidSince.from_dict(
                _paid_since
            )

        _paid_here = d.pop("paid_here", UNSET)
        paid_here: Union[Unset, SupplierStatementSummarySummaryByFindingPaidHere]
        if isinstance(_paid_here, Unset):
            paid_here = UNSET
        else:
            paid_here = SupplierStatementSummarySummaryByFindingPaidHere.from_dict(
                _paid_here
            )

        _number_differs = d.pop("number_differs", UNSET)
        number_differs: Union[
            Unset, SupplierStatementSummarySummaryByFindingNumberDiffers
        ]
        if isinstance(_number_differs, Unset):
            number_differs = UNSET
        else:
            number_differs = (
                SupplierStatementSummarySummaryByFindingNumberDiffers.from_dict(
                    _number_differs
                )
            )

        _not_payable = d.pop("not_payable", UNSET)
        not_payable: Union[Unset, SupplierStatementSummarySummaryByFindingNotPayable]
        if isinstance(_not_payable, Unset):
            not_payable = UNSET
        else:
            not_payable = SupplierStatementSummarySummaryByFindingNotPayable.from_dict(
                _not_payable
            )

        _currency_differs = d.pop("currency_differs", UNSET)
        currency_differs: Union[
            Unset, SupplierStatementSummarySummaryByFindingCurrencyDiffers
        ]
        if isinstance(_currency_differs, Unset):
            currency_differs = UNSET
        else:
            currency_differs = (
                SupplierStatementSummarySummaryByFindingCurrencyDiffers.from_dict(
                    _currency_differs
                )
            )

        _duplicate_line = d.pop("duplicate_line", UNSET)
        duplicate_line: Union[
            Unset, SupplierStatementSummarySummaryByFindingDuplicateLine
        ]
        if isinstance(_duplicate_line, Unset):
            duplicate_line = UNSET
        else:
            duplicate_line = (
                SupplierStatementSummarySummaryByFindingDuplicateLine.from_dict(
                    _duplicate_line
                )
            )

        _credit_matched = d.pop("credit_matched", UNSET)
        credit_matched: Union[
            Unset, SupplierStatementSummarySummaryByFindingCreditMatched
        ]
        if isinstance(_credit_matched, Unset):
            credit_matched = UNSET
        else:
            credit_matched = (
                SupplierStatementSummarySummaryByFindingCreditMatched.from_dict(
                    _credit_matched
                )
            )

        _credit_amount_differs = d.pop("credit_amount_differs", UNSET)
        credit_amount_differs: Union[
            Unset, SupplierStatementSummarySummaryByFindingCreditAmountDiffers
        ]
        if isinstance(_credit_amount_differs, Unset):
            credit_amount_differs = UNSET
        else:
            credit_amount_differs = (
                SupplierStatementSummarySummaryByFindingCreditAmountDiffers.from_dict(
                    _credit_amount_differs
                )
            )

        _credit_missing = d.pop("credit_missing", UNSET)
        credit_missing: Union[
            Unset, SupplierStatementSummarySummaryByFindingCreditMissing
        ]
        if isinstance(_credit_missing, Unset):
            credit_missing = UNSET
        else:
            credit_missing = (
                SupplierStatementSummarySummaryByFindingCreditMissing.from_dict(
                    _credit_missing
                )
            )

        _payment_matched = d.pop("payment_matched", UNSET)
        payment_matched: Union[
            Unset, SupplierStatementSummarySummaryByFindingPaymentMatched
        ]
        if isinstance(_payment_matched, Unset):
            payment_matched = UNSET
        else:
            payment_matched = (
                SupplierStatementSummarySummaryByFindingPaymentMatched.from_dict(
                    _payment_matched
                )
            )

        _payment_unknown = d.pop("payment_unknown", UNSET)
        payment_unknown: Union[
            Unset, SupplierStatementSummarySummaryByFindingPaymentUnknown
        ]
        if isinstance(_payment_unknown, Unset):
            payment_unknown = UNSET
        else:
            payment_unknown = (
                SupplierStatementSummarySummaryByFindingPaymentUnknown.from_dict(
                    _payment_unknown
                )
            )

        _not_on_statement = d.pop("not_on_statement", UNSET)
        not_on_statement: Union[
            Unset, SupplierStatementSummarySummaryByFindingNotOnStatement
        ]
        if isinstance(_not_on_statement, Unset):
            not_on_statement = UNSET
        else:
            not_on_statement = (
                SupplierStatementSummarySummaryByFindingNotOnStatement.from_dict(
                    _not_on_statement
                )
            )

        _credit_not_on_statement = d.pop("credit_not_on_statement", UNSET)
        credit_not_on_statement: Union[
            Unset, SupplierStatementSummarySummaryByFindingCreditNotOnStatement
        ]
        if isinstance(_credit_not_on_statement, Unset):
            credit_not_on_statement = UNSET
        else:
            credit_not_on_statement = (
                SupplierStatementSummarySummaryByFindingCreditNotOnStatement.from_dict(
                    _credit_not_on_statement
                )
            )

        _payment_not_on_statement = d.pop("payment_not_on_statement", UNSET)
        payment_not_on_statement: Union[
            Unset, SupplierStatementSummarySummaryByFindingPaymentNotOnStatement
        ]
        if isinstance(_payment_not_on_statement, Unset):
            payment_not_on_statement = UNSET
        else:
            payment_not_on_statement = (
                SupplierStatementSummarySummaryByFindingPaymentNotOnStatement.from_dict(
                    _payment_not_on_statement
                )
            )

        supplier_statement_summary_summary_by_finding = cls(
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

        supplier_statement_summary_summary_by_finding.additional_properties = d
        return supplier_statement_summary_summary_by_finding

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
