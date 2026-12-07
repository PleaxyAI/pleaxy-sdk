from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.contract_compliance_check import ContractComplianceCheck


T = TypeVar("T", bound="RecheckContractInvoicesResult")


@_attrs_define
class RecheckContractInvoicesResult:
    """
    Attributes:
        checks (Union[Unset, List['ContractComplianceCheck']]):
        rechecked (Union[Unset, float]):
        failed (Union[Unset, float]):
    """

    checks: Union[Unset, List["ContractComplianceCheck"]] = UNSET
    rechecked: Union[Unset, float] = UNSET
    failed: Union[Unset, float] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        checks: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.checks, Unset):
            checks = []
            for checks_item_data in self.checks:
                checks_item = checks_item_data.to_dict()
                checks.append(checks_item)

        rechecked = self.rechecked

        failed = self.failed

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if checks is not UNSET:
            field_dict["checks"] = checks
        if rechecked is not UNSET:
            field_dict["rechecked"] = rechecked
        if failed is not UNSET:
            field_dict["failed"] = failed

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.contract_compliance_check import ContractComplianceCheck

        d = src_dict.copy()
        checks = []
        _checks = d.pop("checks", UNSET)
        for checks_item_data in _checks or []:
            checks_item = ContractComplianceCheck.from_dict(checks_item_data)

            checks.append(checks_item)

        rechecked = d.pop("rechecked", UNSET)

        failed = d.pop("failed", UNSET)

        recheck_contract_invoices_result = cls(
            checks=checks,
            rechecked=rechecked,
            failed=failed,
        )

        recheck_contract_invoices_result.additional_properties = d
        return recheck_contract_invoices_result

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
