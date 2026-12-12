from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.supplier_statement_summary_summary_by_finding import (
        SupplierStatementSummarySummaryByFinding,
    )


T = TypeVar("T", bound="SupplierStatementSummarySummary")


@_attrs_define
class SupplierStatementSummarySummary:
    """
    Attributes:
        lines (Union[Unset, float]):
        agreeing (Union[Unset, float]):
        differences (Union[Unset, float]):
        by_finding (Union[Unset, SupplierStatementSummarySummaryByFinding]):
        statement_balance (Union[Unset, float]):
        ledger_balance (Union[Unset, float]):
        difference (Union[Unset, float]):
        explained (Union[Unset, float]):
        unexplained (Union[Unset, float]):
    """

    lines: Union[Unset, float] = UNSET
    agreeing: Union[Unset, float] = UNSET
    differences: Union[Unset, float] = UNSET
    by_finding: Union[Unset, "SupplierStatementSummarySummaryByFinding"] = UNSET
    statement_balance: Union[Unset, float] = UNSET
    ledger_balance: Union[Unset, float] = UNSET
    difference: Union[Unset, float] = UNSET
    explained: Union[Unset, float] = UNSET
    unexplained: Union[Unset, float] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        lines = self.lines

        agreeing = self.agreeing

        differences = self.differences

        by_finding: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.by_finding, Unset):
            by_finding = self.by_finding.to_dict()

        statement_balance = self.statement_balance

        ledger_balance = self.ledger_balance

        difference = self.difference

        explained = self.explained

        unexplained = self.unexplained

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if lines is not UNSET:
            field_dict["lines"] = lines
        if agreeing is not UNSET:
            field_dict["agreeing"] = agreeing
        if differences is not UNSET:
            field_dict["differences"] = differences
        if by_finding is not UNSET:
            field_dict["byFinding"] = by_finding
        if statement_balance is not UNSET:
            field_dict["statementBalance"] = statement_balance
        if ledger_balance is not UNSET:
            field_dict["ledgerBalance"] = ledger_balance
        if difference is not UNSET:
            field_dict["difference"] = difference
        if explained is not UNSET:
            field_dict["explained"] = explained
        if unexplained is not UNSET:
            field_dict["unexplained"] = unexplained

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.supplier_statement_summary_summary_by_finding import (
            SupplierStatementSummarySummaryByFinding,
        )

        d = src_dict.copy()
        lines = d.pop("lines", UNSET)

        agreeing = d.pop("agreeing", UNSET)

        differences = d.pop("differences", UNSET)

        _by_finding = d.pop("byFinding", UNSET)
        by_finding: Union[Unset, SupplierStatementSummarySummaryByFinding]
        if isinstance(_by_finding, Unset):
            by_finding = UNSET
        else:
            by_finding = SupplierStatementSummarySummaryByFinding.from_dict(_by_finding)

        statement_balance = d.pop("statementBalance", UNSET)

        ledger_balance = d.pop("ledgerBalance", UNSET)

        difference = d.pop("difference", UNSET)

        explained = d.pop("explained", UNSET)

        unexplained = d.pop("unexplained", UNSET)

        supplier_statement_summary_summary = cls(
            lines=lines,
            agreeing=agreeing,
            differences=differences,
            by_finding=by_finding,
            statement_balance=statement_balance,
            ledger_balance=ledger_balance,
            difference=difference,
            explained=explained,
            unexplained=unexplained,
        )

        supplier_statement_summary_summary.additional_properties = d
        return supplier_statement_summary_summary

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
