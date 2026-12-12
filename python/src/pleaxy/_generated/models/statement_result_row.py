from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.statement_result_row_finding import (
    StatementResultRowFinding,
    check_statement_result_row_finding,
)
from ..models.statement_result_row_matched_by import (
    StatementResultRowMatchedBy,
    check_statement_result_row_matched_by,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.statement_document_ref import StatementDocumentRef
    from ..models.statement_line import StatementLine


T = TypeVar("T", bound="StatementResultRow")


@_attrs_define
class StatementResultRow:
    """
    Attributes:
        finding (Union[Unset, StatementResultRowFinding]):
        line (Union[Unset, StatementLine]):
        document (Union[Unset, StatementDocumentRef]):
        matched_by (Union[Unset, StatementResultRowMatchedBy]):
        impact (Union[Unset, float]):
    """

    finding: Union[Unset, StatementResultRowFinding] = UNSET
    line: Union[Unset, "StatementLine"] = UNSET
    document: Union[Unset, "StatementDocumentRef"] = UNSET
    matched_by: Union[Unset, StatementResultRowMatchedBy] = UNSET
    impact: Union[Unset, float] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        finding: Union[Unset, str] = UNSET
        if not isinstance(self.finding, Unset):
            finding = self.finding

        line: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.line, Unset):
            line = self.line.to_dict()

        document: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.document, Unset):
            document = self.document.to_dict()

        matched_by: Union[Unset, str] = UNSET
        if not isinstance(self.matched_by, Unset):
            matched_by = self.matched_by

        impact = self.impact

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if finding is not UNSET:
            field_dict["finding"] = finding
        if line is not UNSET:
            field_dict["line"] = line
        if document is not UNSET:
            field_dict["document"] = document
        if matched_by is not UNSET:
            field_dict["matchedBy"] = matched_by
        if impact is not UNSET:
            field_dict["impact"] = impact

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.statement_document_ref import StatementDocumentRef
        from ..models.statement_line import StatementLine

        d = src_dict.copy()
        _finding = d.pop("finding", UNSET)
        finding: Union[Unset, StatementResultRowFinding]
        if isinstance(_finding, Unset):
            finding = UNSET
        else:
            finding = check_statement_result_row_finding(_finding)

        _line = d.pop("line", UNSET)
        line: Union[Unset, StatementLine]
        if isinstance(_line, Unset):
            line = UNSET
        else:
            line = StatementLine.from_dict(_line)

        _document = d.pop("document", UNSET)
        document: Union[Unset, StatementDocumentRef]
        if isinstance(_document, Unset):
            document = UNSET
        else:
            document = StatementDocumentRef.from_dict(_document)

        _matched_by = d.pop("matchedBy", UNSET)
        matched_by: Union[Unset, StatementResultRowMatchedBy]
        if isinstance(_matched_by, Unset):
            matched_by = UNSET
        else:
            matched_by = check_statement_result_row_matched_by(_matched_by)

        impact = d.pop("impact", UNSET)

        statement_result_row = cls(
            finding=finding,
            line=line,
            document=document,
            matched_by=matched_by,
            impact=impact,
        )

        statement_result_row.additional_properties = d
        return statement_result_row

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
