from __future__ import annotations

from collections.abc import Mapping
from typing import TYPE_CHECKING, Any, TypeVar, cast

from attrs import define as _attrs_define
from attrs import field as _attrs_field
from typing_extensions import Self

from ..models.list_ai_invoicers_item_billing_item import (
    ListAiInvoicersItemBillingItem,
    check_list_ai_invoicers_item_billing_item,
)
from ..models.list_ai_invoicers_item_credential import (
    ListAiInvoicersItemCredential,
    check_list_ai_invoicers_item_credential,
)
from ..models.list_ai_invoicers_item_id import (
    ListAiInvoicersItemId,
    check_list_ai_invoicers_item_id,
)
from ..models.list_ai_invoicers_item_shape import (
    ListAiInvoicersItemShape,
    check_list_ai_invoicers_item_shape,
)
from ..models.list_ai_invoicers_item_tier import (
    ListAiInvoicersItemTier,
    check_list_ai_invoicers_item_tier,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.list_ai_invoicers_item_legal_entities_item import (
        ListAiInvoicersItemLegalEntitiesItem,
    )


T = TypeVar("T", bound="ListAiInvoicersItem")


@_attrs_define
class ListAiInvoicersItem:
    """
    Attributes:
        id (ListAiInvoicersItemId):
        name (str | Unset):
        legal_entities (list[ListAiInvoicersItemLegalEntitiesItem] | Unset):
        billing_currencies (list[str] | Unset):
        billing (list[ListAiInvoicersItemBillingItem] | Unset):
        sender_domains (list[str] | Unset):
        credential (ListAiInvoicersItemCredential | Unset):
        tier (ListAiInvoicersItemTier | Unset):
        shape (ListAiInvoicersItemShape | Unset):
        credential_can_change_billing (bool | Unset):
        credential_has_admin_rights (bool | Unset):
        contact_hint (str | Unset):
        connectable (bool | Unset):
    """

    id: ListAiInvoicersItemId
    name: str | Unset = UNSET
    legal_entities: list[ListAiInvoicersItemLegalEntitiesItem] | Unset = UNSET
    billing_currencies: list[str] | Unset = UNSET
    billing: list[ListAiInvoicersItemBillingItem] | Unset = UNSET
    sender_domains: list[str] | Unset = UNSET
    credential: ListAiInvoicersItemCredential | Unset = UNSET
    tier: ListAiInvoicersItemTier | Unset = UNSET
    shape: ListAiInvoicersItemShape | Unset = UNSET
    credential_can_change_billing: bool | Unset = UNSET
    credential_has_admin_rights: bool | Unset = UNSET
    contact_hint: str | Unset = UNSET
    connectable: bool | Unset = UNSET
    additional_properties: dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> dict[str, Any]:
        id: str = self.id

        name = self.name

        legal_entities: list[dict[str, Any]] | Unset = UNSET
        if not isinstance(self.legal_entities, Unset):
            legal_entities = []
            for legal_entities_item_data in self.legal_entities:
                legal_entities_item = legal_entities_item_data.to_dict()
                legal_entities.append(legal_entities_item)

        billing_currencies: list[str] | Unset = UNSET
        if not isinstance(self.billing_currencies, Unset):
            billing_currencies = self.billing_currencies

        billing: list[str] | Unset = UNSET
        if not isinstance(self.billing, Unset):
            billing = []
            for billing_item_data in self.billing:
                billing_item: str = billing_item_data
                billing.append(billing_item)

        sender_domains: list[str] | Unset = UNSET
        if not isinstance(self.sender_domains, Unset):
            sender_domains = self.sender_domains

        credential: str | Unset = UNSET
        if not isinstance(self.credential, Unset):
            credential = self.credential

        tier: str | Unset = UNSET
        if not isinstance(self.tier, Unset):
            tier = self.tier

        shape: str | Unset = UNSET
        if not isinstance(self.shape, Unset):
            shape = self.shape

        credential_can_change_billing = self.credential_can_change_billing

        credential_has_admin_rights = self.credential_has_admin_rights

        contact_hint = self.contact_hint

        connectable = self.connectable

        field_dict: dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if name is not UNSET:
            field_dict["name"] = name
        if legal_entities is not UNSET:
            field_dict["legalEntities"] = legal_entities
        if billing_currencies is not UNSET:
            field_dict["billingCurrencies"] = billing_currencies
        if billing is not UNSET:
            field_dict["billing"] = billing
        if sender_domains is not UNSET:
            field_dict["senderDomains"] = sender_domains
        if credential is not UNSET:
            field_dict["credential"] = credential
        if tier is not UNSET:
            field_dict["tier"] = tier
        if shape is not UNSET:
            field_dict["shape"] = shape
        if credential_can_change_billing is not UNSET:
            field_dict["credentialCanChangeBilling"] = credential_can_change_billing
        if credential_has_admin_rights is not UNSET:
            field_dict["credentialHasAdminRights"] = credential_has_admin_rights
        if contact_hint is not UNSET:
            field_dict["contactHint"] = contact_hint
        if connectable is not UNSET:
            field_dict["connectable"] = connectable

        return field_dict

    @classmethod
    def from_dict(cls, src_dict: Mapping[str, Any]) -> Self:
        from ..models.list_ai_invoicers_item_legal_entities_item import (
            ListAiInvoicersItemLegalEntitiesItem,
        )

        d = dict(src_dict)
        id = check_list_ai_invoicers_item_id(d.pop("id"))

        name = d.pop("name", UNSET)

        _legal_entities = d.pop("legalEntities", UNSET)
        legal_entities: list[ListAiInvoicersItemLegalEntitiesItem] | Unset = UNSET
        if _legal_entities is not UNSET:
            legal_entities = []
            for legal_entities_item_data in _legal_entities:
                legal_entities_item = ListAiInvoicersItemLegalEntitiesItem.from_dict(
                    legal_entities_item_data
                )

                legal_entities.append(legal_entities_item)

        billing_currencies = cast(list[str], d.pop("billingCurrencies", UNSET))

        _billing = d.pop("billing", UNSET)
        billing: list[ListAiInvoicersItemBillingItem] | Unset = UNSET
        if _billing is not UNSET:
            billing = []
            for billing_item_data in _billing:
                billing_item = check_list_ai_invoicers_item_billing_item(
                    billing_item_data
                )

                billing.append(billing_item)

        sender_domains = cast(list[str], d.pop("senderDomains", UNSET))

        _credential = d.pop("credential", UNSET)
        credential: ListAiInvoicersItemCredential | Unset
        if isinstance(_credential, Unset):
            credential = UNSET
        else:
            credential = check_list_ai_invoicers_item_credential(_credential)

        _tier = d.pop("tier", UNSET)
        tier: ListAiInvoicersItemTier | Unset
        if isinstance(_tier, Unset):
            tier = UNSET
        else:
            tier = check_list_ai_invoicers_item_tier(_tier)

        _shape = d.pop("shape", UNSET)
        shape: ListAiInvoicersItemShape | Unset
        if isinstance(_shape, Unset):
            shape = UNSET
        else:
            shape = check_list_ai_invoicers_item_shape(_shape)

        credential_can_change_billing = d.pop("credentialCanChangeBilling", UNSET)

        credential_has_admin_rights = d.pop("credentialHasAdminRights", UNSET)

        contact_hint = d.pop("contactHint", UNSET)

        connectable = d.pop("connectable", UNSET)

        list_ai_invoicers_item = cls(
            id=id,
            name=name,
            legal_entities=legal_entities,
            billing_currencies=billing_currencies,
            billing=billing,
            sender_domains=sender_domains,
            credential=credential,
            tier=tier,
            shape=shape,
            credential_can_change_billing=credential_can_change_billing,
            credential_has_admin_rights=credential_has_admin_rights,
            contact_hint=contact_hint,
            connectable=connectable,
        )

        list_ai_invoicers_item.additional_properties = d
        return list_ai_invoicers_item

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
