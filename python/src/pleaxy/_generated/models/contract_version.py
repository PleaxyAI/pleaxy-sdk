from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.contract_version_status import (
    ContractVersionStatus,
    check_contract_version_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contract_acknowledgement import ContractAcknowledgement
    from ..models.contract_term import ContractTerm
    from ..models.contract_version_price_increase_unchecked import (
        ContractVersionPriceIncreaseUnchecked,
    )
    from ..models.price_increase_finding import PriceIncreaseFinding


T = TypeVar("T", bound="ContractVersion")


@_attrs_define
class ContractVersion:
    """
    Attributes:
        contract_id (Union[Unset, str]):
        version (Union[Unset, float]):
        effective_from (Union[Unset, str]):
        created_at (Union[Unset, str]):
        created_by (Union[Unset, str]):
        changed_fields (Union[Unset, List[str]]):
        source_import_id (Union[Unset, str]):
        supplier_acknowledgement (Union[Unset, ContractAcknowledgement]):
        price_increases (Union[Unset, List['PriceIncreaseFinding']]):
        price_increase_unchecked (Union[Unset, ContractVersionPriceIncreaseUnchecked]):
        status (Union[Unset, ContractVersionStatus]):
        currency (Union[Unset, str]):
        tolerance_pct (Union[Unset, float]):
        start_date (Union[Unset, str]):
        end_date (Union[Unset, str]):
        total_cap_amount (Union[Unset, float]):
        terms (Union[Unset, List['ContractTerm']]):
    """

    contract_id: Union[Unset, str] = UNSET
    version: Union[Unset, float] = UNSET
    effective_from: Union[Unset, str] = UNSET
    created_at: Union[Unset, str] = UNSET
    created_by: Union[Unset, str] = UNSET
    changed_fields: Union[Unset, List[str]] = UNSET
    source_import_id: Union[Unset, str] = UNSET
    supplier_acknowledgement: Union[Unset, "ContractAcknowledgement"] = UNSET
    price_increases: Union[Unset, List["PriceIncreaseFinding"]] = UNSET
    price_increase_unchecked: Union[Unset, "ContractVersionPriceIncreaseUnchecked"] = (
        UNSET
    )
    status: Union[Unset, ContractVersionStatus] = UNSET
    currency: Union[Unset, str] = UNSET
    tolerance_pct: Union[Unset, float] = UNSET
    start_date: Union[Unset, str] = UNSET
    end_date: Union[Unset, str] = UNSET
    total_cap_amount: Union[Unset, float] = UNSET
    terms: Union[Unset, List["ContractTerm"]] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        contract_id = self.contract_id

        version = self.version

        effective_from = self.effective_from

        created_at = self.created_at

        created_by = self.created_by

        changed_fields: Union[Unset, List[str]] = UNSET
        if not isinstance(self.changed_fields, Unset):
            changed_fields = self.changed_fields

        source_import_id = self.source_import_id

        supplier_acknowledgement: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.supplier_acknowledgement, Unset):
            supplier_acknowledgement = self.supplier_acknowledgement.to_dict()

        price_increases: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.price_increases, Unset):
            price_increases = []
            for price_increases_item_data in self.price_increases:
                price_increases_item = price_increases_item_data.to_dict()
                price_increases.append(price_increases_item)

        price_increase_unchecked: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.price_increase_unchecked, Unset):
            price_increase_unchecked = self.price_increase_unchecked.to_dict()

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        currency = self.currency

        tolerance_pct = self.tolerance_pct

        start_date = self.start_date

        end_date = self.end_date

        total_cap_amount = self.total_cap_amount

        terms: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.terms, Unset):
            terms = []
            for terms_item_data in self.terms:
                terms_item = terms_item_data.to_dict()
                terms.append(terms_item)

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if contract_id is not UNSET:
            field_dict["contractId"] = contract_id
        if version is not UNSET:
            field_dict["version"] = version
        if effective_from is not UNSET:
            field_dict["effectiveFrom"] = effective_from
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if created_by is not UNSET:
            field_dict["createdBy"] = created_by
        if changed_fields is not UNSET:
            field_dict["changedFields"] = changed_fields
        if source_import_id is not UNSET:
            field_dict["sourceImportId"] = source_import_id
        if supplier_acknowledgement is not UNSET:
            field_dict["supplierAcknowledgement"] = supplier_acknowledgement
        if price_increases is not UNSET:
            field_dict["priceIncreases"] = price_increases
        if price_increase_unchecked is not UNSET:
            field_dict["priceIncreaseUnchecked"] = price_increase_unchecked
        if status is not UNSET:
            field_dict["status"] = status
        if currency is not UNSET:
            field_dict["currency"] = currency
        if tolerance_pct is not UNSET:
            field_dict["tolerancePct"] = tolerance_pct
        if start_date is not UNSET:
            field_dict["startDate"] = start_date
        if end_date is not UNSET:
            field_dict["endDate"] = end_date
        if total_cap_amount is not UNSET:
            field_dict["totalCapAmount"] = total_cap_amount
        if terms is not UNSET:
            field_dict["terms"] = terms

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.contract_acknowledgement import ContractAcknowledgement
        from ..models.contract_term import ContractTerm
        from ..models.contract_version_price_increase_unchecked import (
            ContractVersionPriceIncreaseUnchecked,
        )
        from ..models.price_increase_finding import PriceIncreaseFinding

        d = src_dict.copy()
        contract_id = d.pop("contractId", UNSET)

        version = d.pop("version", UNSET)

        effective_from = d.pop("effectiveFrom", UNSET)

        created_at = d.pop("createdAt", UNSET)

        created_by = d.pop("createdBy", UNSET)

        changed_fields = cast(List[str], d.pop("changedFields", UNSET))

        source_import_id = d.pop("sourceImportId", UNSET)

        _supplier_acknowledgement = d.pop("supplierAcknowledgement", UNSET)
        supplier_acknowledgement: Union[Unset, ContractAcknowledgement]
        if isinstance(_supplier_acknowledgement, Unset):
            supplier_acknowledgement = UNSET
        else:
            supplier_acknowledgement = ContractAcknowledgement.from_dict(
                _supplier_acknowledgement
            )

        price_increases = []
        _price_increases = d.pop("priceIncreases", UNSET)
        for price_increases_item_data in _price_increases or []:
            price_increases_item = PriceIncreaseFinding.from_dict(
                price_increases_item_data
            )

            price_increases.append(price_increases_item)

        _price_increase_unchecked = d.pop("priceIncreaseUnchecked", UNSET)
        price_increase_unchecked: Union[Unset, ContractVersionPriceIncreaseUnchecked]
        if isinstance(_price_increase_unchecked, Unset):
            price_increase_unchecked = UNSET
        else:
            price_increase_unchecked = ContractVersionPriceIncreaseUnchecked.from_dict(
                _price_increase_unchecked
            )

        _status = d.pop("status", UNSET)
        status: Union[Unset, ContractVersionStatus]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_contract_version_status(_status)

        currency = d.pop("currency", UNSET)

        tolerance_pct = d.pop("tolerancePct", UNSET)

        start_date = d.pop("startDate", UNSET)

        end_date = d.pop("endDate", UNSET)

        total_cap_amount = d.pop("totalCapAmount", UNSET)

        terms = []
        _terms = d.pop("terms", UNSET)
        for terms_item_data in _terms or []:
            terms_item = ContractTerm.from_dict(terms_item_data)

            terms.append(terms_item)

        contract_version = cls(
            contract_id=contract_id,
            version=version,
            effective_from=effective_from,
            created_at=created_at,
            created_by=created_by,
            changed_fields=changed_fields,
            source_import_id=source_import_id,
            supplier_acknowledgement=supplier_acknowledgement,
            price_increases=price_increases,
            price_increase_unchecked=price_increase_unchecked,
            status=status,
            currency=currency,
            tolerance_pct=tolerance_pct,
            start_date=start_date,
            end_date=end_date,
            total_cap_amount=total_cap_amount,
            terms=terms,
        )

        contract_version.additional_properties = d
        return contract_version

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
