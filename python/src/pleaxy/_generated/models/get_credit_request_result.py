from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.buyer_credit_note_view import BuyerCreditNoteView
    from ..models.claim_filing import ClaimFiling
    from ..models.credit_request_hold import CreditRequestHold
    from ..models.get_credit_request_result_credit_request import (
        GetCreditRequestResultCreditRequest,
    )


T = TypeVar("T", bound="GetCreditRequestResult")


@_attrs_define
class GetCreditRequestResult:
    """
    Attributes:
        filing (Union[Unset, ClaimFiling]):
        hold (Union[Unset, CreditRequestHold]):
        credit_request (Union[Unset, GetCreditRequestResultCreditRequest]):
        suggested_credit_notes (Union[Unset, List['BuyerCreditNoteView']]):
    """

    filing: Union[Unset, "ClaimFiling"] = UNSET
    hold: Union[Unset, "CreditRequestHold"] = UNSET
    credit_request: Union[Unset, "GetCreditRequestResultCreditRequest"] = UNSET
    suggested_credit_notes: Union[Unset, List["BuyerCreditNoteView"]] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        filing: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.filing, Unset):
            filing = self.filing.to_dict()

        hold: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.hold, Unset):
            hold = self.hold.to_dict()

        credit_request: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.credit_request, Unset):
            credit_request = self.credit_request.to_dict()

        suggested_credit_notes: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.suggested_credit_notes, Unset):
            suggested_credit_notes = []
            for suggested_credit_notes_item_data in self.suggested_credit_notes:
                suggested_credit_notes_item = suggested_credit_notes_item_data.to_dict()
                suggested_credit_notes.append(suggested_credit_notes_item)

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if filing is not UNSET:
            field_dict["filing"] = filing
        if hold is not UNSET:
            field_dict["hold"] = hold
        if credit_request is not UNSET:
            field_dict["creditRequest"] = credit_request
        if suggested_credit_notes is not UNSET:
            field_dict["suggestedCreditNotes"] = suggested_credit_notes

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.buyer_credit_note_view import BuyerCreditNoteView
        from ..models.claim_filing import ClaimFiling
        from ..models.credit_request_hold import CreditRequestHold
        from ..models.get_credit_request_result_credit_request import (
            GetCreditRequestResultCreditRequest,
        )

        d = src_dict.copy()
        _filing = d.pop("filing", UNSET)
        filing: Union[Unset, ClaimFiling]
        if isinstance(_filing, Unset):
            filing = UNSET
        else:
            filing = ClaimFiling.from_dict(_filing)

        _hold = d.pop("hold", UNSET)
        hold: Union[Unset, CreditRequestHold]
        if isinstance(_hold, Unset):
            hold = UNSET
        else:
            hold = CreditRequestHold.from_dict(_hold)

        _credit_request = d.pop("creditRequest", UNSET)
        credit_request: Union[Unset, GetCreditRequestResultCreditRequest]
        if isinstance(_credit_request, Unset):
            credit_request = UNSET
        else:
            credit_request = GetCreditRequestResultCreditRequest.from_dict(
                _credit_request
            )

        suggested_credit_notes = []
        _suggested_credit_notes = d.pop("suggestedCreditNotes", UNSET)
        for suggested_credit_notes_item_data in _suggested_credit_notes or []:
            suggested_credit_notes_item = BuyerCreditNoteView.from_dict(
                suggested_credit_notes_item_data
            )

            suggested_credit_notes.append(suggested_credit_notes_item)

        get_credit_request_result = cls(
            filing=filing,
            hold=hold,
            credit_request=credit_request,
            suggested_credit_notes=suggested_credit_notes,
        )

        get_credit_request_result.additional_properties = d
        return get_credit_request_result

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
