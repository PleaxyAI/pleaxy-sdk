from __future__ import annotations

from collections.abc import Mapping
from typing import Any, TypeVar

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..types import UNSET, Unset

T = TypeVar("T", bound="FocusAzureSourceInput")


@_attrs_define
class FocusAzureSourceInput:
    """
    Attributes:
        storage_account (str):
        container (str):
        directory (str | Unset):
    """

    storage_account: str
    container: str
    directory: str | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        storage_account = self.storage_account

        container = self.container

        directory = self.directory

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "storageAccount": storage_account,
                "container": container,
            }
        )
        if directory is not UNSET:
            field_dict["directory"] = directory

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        d = dict(src_dict)
        storage_account = d.pop("storageAccount")

        container = d.pop("container")

        directory = d.pop("directory", UNSET)

        focus_azure_source_input = cls(
            storage_account=storage_account,
            container=container,
            directory=directory,
        )

        focus_azure_source_input.additional_properties = d
        return focus_azure_source_input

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
