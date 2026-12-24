from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.supplier_risk_level import SupplierRiskLevel, check_supplier_risk_level
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.supplier_risk_bank import SupplierRiskBank
    from ..models.supplier_risk_expiring_documents import SupplierRiskExpiringDocuments
    from ..models.supplier_risk_flagged_answers import SupplierRiskFlaggedAnswers
    from ..models.supplier_risk_missing_documents import SupplierRiskMissingDocuments
    from ..models.supplier_risk_screening import SupplierRiskScreening


T = TypeVar("T", bound="SupplierRisk")


@_attrs_define
class SupplierRisk:
    """
    Attributes:
        connection_id (str | Unset):
        supplier_name (str | Unset):
        level (SupplierRiskLevel | Unset):
        bank (SupplierRiskBank | Unset):
        screening (SupplierRiskScreening | Unset):
        flagged_answers (SupplierRiskFlaggedAnswers | Unset):
        missing_documents (SupplierRiskMissingDocuments | Unset):
        expiring_documents (SupplierRiskExpiringDocuments | Unset):
    """

    connection_id: str | Unset = UNSET
    supplier_name: str | Unset = UNSET
    level: SupplierRiskLevel | Unset = UNSET
    bank: SupplierRiskBank | Unset = UNSET
    screening: SupplierRiskScreening | Unset = UNSET
    flagged_answers: SupplierRiskFlaggedAnswers | Unset = UNSET
    missing_documents: SupplierRiskMissingDocuments | Unset = UNSET
    expiring_documents: SupplierRiskExpiringDocuments | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        connection_id = self.connection_id

        supplier_name = self.supplier_name

        level: str | Unset = UNSET
        if not isinstance(self.level, Unset):
            level = self.level

        bank: dict[str, Any] | Unset = UNSET
        if not isinstance(self.bank, Unset):
            bank = self.bank.to_dict()

        screening: dict[str, Any] | Unset = UNSET
        if not isinstance(self.screening, Unset):
            screening = self.screening.to_dict()

        flagged_answers: dict[str, Any] | Unset = UNSET
        if not isinstance(self.flagged_answers, Unset):
            flagged_answers = self.flagged_answers.to_dict()

        missing_documents: dict[str, Any] | Unset = UNSET
        if not isinstance(self.missing_documents, Unset):
            missing_documents = self.missing_documents.to_dict()

        expiring_documents: dict[str, Any] | Unset = UNSET
        if not isinstance(self.expiring_documents, Unset):
            expiring_documents = self.expiring_documents.to_dict()

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if connection_id is not UNSET:
            field_dict["connectionId"] = connection_id
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name
        if level is not UNSET:
            field_dict["level"] = level
        if bank is not UNSET:
            field_dict["bank"] = bank
        if screening is not UNSET:
            field_dict["screening"] = screening
        if flagged_answers is not UNSET:
            field_dict["flaggedAnswers"] = flagged_answers
        if missing_documents is not UNSET:
            field_dict["missingDocuments"] = missing_documents
        if expiring_documents is not UNSET:
            field_dict["expiringDocuments"] = expiring_documents

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.supplier_risk_bank import SupplierRiskBank
        from ..models.supplier_risk_expiring_documents import (
            SupplierRiskExpiringDocuments,
        )
        from ..models.supplier_risk_flagged_answers import SupplierRiskFlaggedAnswers
        from ..models.supplier_risk_missing_documents import (
            SupplierRiskMissingDocuments,
        )
        from ..models.supplier_risk_screening import SupplierRiskScreening

        d = dict(src_dict)
        connection_id = d.pop("connectionId", UNSET)

        supplier_name = d.pop("supplierName", UNSET)

        _level = d.pop("level", UNSET)
        level: SupplierRiskLevel | Unset
        if isinstance(_level, Unset):
            level = UNSET
        else:
            level = check_supplier_risk_level(_level)

        _bank = d.pop("bank", UNSET)
        bank: SupplierRiskBank | Unset
        if isinstance(_bank, Unset):
            bank = UNSET
        else:
            bank = SupplierRiskBank.from_dict(_bank)

        _screening = d.pop("screening", UNSET)
        screening: SupplierRiskScreening | Unset
        if isinstance(_screening, Unset):
            screening = UNSET
        else:
            screening = SupplierRiskScreening.from_dict(_screening)

        _flagged_answers = d.pop("flaggedAnswers", UNSET)
        flagged_answers: SupplierRiskFlaggedAnswers | Unset
        if isinstance(_flagged_answers, Unset):
            flagged_answers = UNSET
        else:
            flagged_answers = SupplierRiskFlaggedAnswers.from_dict(_flagged_answers)

        _missing_documents = d.pop("missingDocuments", UNSET)
        missing_documents: SupplierRiskMissingDocuments | Unset
        if isinstance(_missing_documents, Unset):
            missing_documents = UNSET
        else:
            missing_documents = SupplierRiskMissingDocuments.from_dict(
                _missing_documents
            )

        _expiring_documents = d.pop("expiringDocuments", UNSET)
        expiring_documents: SupplierRiskExpiringDocuments | Unset
        if isinstance(_expiring_documents, Unset):
            expiring_documents = UNSET
        else:
            expiring_documents = SupplierRiskExpiringDocuments.from_dict(
                _expiring_documents
            )

        supplier_risk = cls(
            connection_id=connection_id,
            supplier_name=supplier_name,
            level=level,
            bank=bank,
            screening=screening,
            flagged_answers=flagged_answers,
            missing_documents=missing_documents,
            expiring_documents=expiring_documents,
        )

        supplier_risk.additional_properties = d
        return supplier_risk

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
