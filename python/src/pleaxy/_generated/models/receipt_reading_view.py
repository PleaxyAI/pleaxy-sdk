from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.receipt_reading_view_status import (
    ReceiptReadingViewStatus,
    check_receipt_reading_view_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.receipt_reading import ReceiptReading
    from ..models.receipt_reading_view_error_params import ReceiptReadingViewErrorParams


T = TypeVar("T", bound="ReceiptReadingView")


@_attrs_define
class ReceiptReadingView:
    """
    Attributes:
        po_id (Union[Unset, str]):
        file_id (Union[Unset, str]):
        file_name (Union[Unset, str]):
        status (Union[Unset, ReceiptReadingViewStatus]):
        started_at (Union[Unset, str]):
        finished_at (Union[Unset, str]):
        reading (Union[Unset, ReceiptReading]):
        error (Union[Unset, str]):
        error_message_id (Union[Unset, str]):
        error_params (Union[Unset, ReceiptReadingViewErrorParams]):
    """

    po_id: Union[Unset, str] = UNSET
    file_id: Union[Unset, str] = UNSET
    file_name: Union[Unset, str] = UNSET
    status: Union[Unset, ReceiptReadingViewStatus] = UNSET
    started_at: Union[Unset, str] = UNSET
    finished_at: Union[Unset, str] = UNSET
    reading: Union[Unset, "ReceiptReading"] = UNSET
    error: Union[Unset, str] = UNSET
    error_message_id: Union[Unset, str] = UNSET
    error_params: Union[Unset, "ReceiptReadingViewErrorParams"] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        po_id = self.po_id

        file_id = self.file_id

        file_name = self.file_name

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        started_at = self.started_at

        finished_at = self.finished_at

        reading: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.reading, Unset):
            reading = self.reading.to_dict()

        error = self.error

        error_message_id = self.error_message_id

        error_params: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.error_params, Unset):
            error_params = self.error_params.to_dict()

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update({})
        if po_id is not UNSET:
            field_dict["poId"] = po_id
        if file_id is not UNSET:
            field_dict["fileId"] = file_id
        if file_name is not UNSET:
            field_dict["fileName"] = file_name
        if status is not UNSET:
            field_dict["status"] = status
        if started_at is not UNSET:
            field_dict["startedAt"] = started_at
        if finished_at is not UNSET:
            field_dict["finishedAt"] = finished_at
        if reading is not UNSET:
            field_dict["reading"] = reading
        if error is not UNSET:
            field_dict["error"] = error
        if error_message_id is not UNSET:
            field_dict["errorMessageId"] = error_message_id
        if error_params is not UNSET:
            field_dict["errorParams"] = error_params

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.receipt_reading import ReceiptReading
        from ..models.receipt_reading_view_error_params import (
            ReceiptReadingViewErrorParams,
        )

        d = src_dict.copy()
        po_id = d.pop("poId", UNSET)

        file_id = d.pop("fileId", UNSET)

        file_name = d.pop("fileName", UNSET)

        _status = d.pop("status", UNSET)
        status: Union[Unset, ReceiptReadingViewStatus]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_receipt_reading_view_status(_status)

        started_at = d.pop("startedAt", UNSET)

        finished_at = d.pop("finishedAt", UNSET)

        _reading = d.pop("reading", UNSET)
        reading: Union[Unset, ReceiptReading]
        if isinstance(_reading, Unset):
            reading = UNSET
        else:
            reading = ReceiptReading.from_dict(_reading)

        error = d.pop("error", UNSET)

        error_message_id = d.pop("errorMessageId", UNSET)

        _error_params = d.pop("errorParams", UNSET)
        error_params: Union[Unset, ReceiptReadingViewErrorParams]
        if isinstance(_error_params, Unset):
            error_params = UNSET
        else:
            error_params = ReceiptReadingViewErrorParams.from_dict(_error_params)

        receipt_reading_view = cls(
            po_id=po_id,
            file_id=file_id,
            file_name=file_name,
            status=status,
            started_at=started_at,
            finished_at=finished_at,
            reading=reading,
            error=error,
            error_message_id=error_message_id,
            error_params=error_params,
        )

        receipt_reading_view.additional_properties = d
        return receipt_reading_view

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
