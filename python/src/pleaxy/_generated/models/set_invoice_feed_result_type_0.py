from typing import TYPE_CHECKING, Any, Dict, List, Type, TypeVar, Union

from attrs import define as _attrs_define
from attrs import field as _attrs_field

from ..models.set_invoice_feed_result_type_0_ai_provider import (
    SetInvoiceFeedResultType0AiProvider,
    check_set_invoice_feed_result_type_0_ai_provider,
)
from ..models.set_invoice_feed_result_type_0_cloud_provider import (
    SetInvoiceFeedResultType0CloudProvider,
    check_set_invoice_feed_result_type_0_cloud_provider,
)
from ..models.set_invoice_feed_result_type_0_feed_readiness import (
    SetInvoiceFeedResultType0FeedReadiness,
    check_set_invoice_feed_result_type_0_feed_readiness,
)
from ..models.set_invoice_feed_result_type_0_origin import (
    SetInvoiceFeedResultType0Origin,
    check_set_invoice_feed_result_type_0_origin,
)
from ..models.set_invoice_feed_result_type_0_status import (
    SetInvoiceFeedResultType0Status,
    check_set_invoice_feed_result_type_0_status,
)
from ..types import UNSET, Unset

if TYPE_CHECKING:
    from ..models.early_payment_standing_offer import EarlyPaymentStandingOffer
    from ..models.invite_bounce import InviteBounce
    from ..models.late_fee_terms import LateFeeTerms
    from ..models.questionnaire_field_def import QuestionnaireFieldDef
    from ..models.questionnaire_response_item import QuestionnaireResponseItem
    from ..models.supplier_region_request import SupplierRegionRequest


T = TypeVar("T", bound="SetInvoiceFeedResultType0")


@_attrs_define
class SetInvoiceFeedResultType0:
    """
    Attributes:
        id (str):
        feed_readiness (Union[Unset, SetInvoiceFeedResultType0FeedReadiness]):
        buyer_org_id (Union[Unset, str]):
        buyer_name (Union[Unset, str]):
        supplier_org_id (Union[Unset, str]):
        supplier_name (Union[Unset, str]):
        invited_as_name (Union[Unset, str]):
        supplier_contact_email (Union[Unset, str]):
        status (Union[Unset, SetInvoiceFeedResultType0Status]):
        origin (Union[Unset, SetInvoiceFeedResultType0Origin]):
        questionnaire_requested (Union[Unset, bool]):
        questionnaire_template_id (Union[Unset, str]):
        questionnaire_template_version (Union[Unset, float]):
        fields (Union[Unset, List['QuestionnaireFieldDef']]):
        responses (Union[Unset, List['QuestionnaireResponseItem']]):
        created_at (Union[Unset, str]):
        invited_at (Union[Unset, str]):
        invite_bounce (Union[Unset, InviteBounce]):
        responded_at (Union[Unset, str]):
        reviewed_at (Union[Unset, str]):
        reviewed_by (Union[Unset, str]):
        rejection_reason (Union[Unset, str]):
        cloud_provider (Union[Unset, SetInvoiceFeedResultType0CloudProvider]):
        ai_provider (Union[Unset, SetInvoiceFeedResultType0AiProvider]):
        billing_currency (Union[Unset, str]):
        payment_currency (Union[Unset, str]):
        off_platform_invoices_recorded (Union[Unset, bool]):
        supplier_region (Union[Unset, SupplierRegionRequest]):
        accepted_region_name (Union[Unset, str]):
        accepted_region_matches_request (Union[Unset, bool]):
        invoice_feed_enabled (Union[Unset, bool]):
        invoice_feed_updated_at (Union[Unset, str]):
        invoice_feed_updated_by (Union[Unset, str]):
        comments_muted (Union[Unset, bool]):
        comments_muted_at (Union[Unset, str]):
        comments_muted_by (Union[Unset, str]):
        feed_last_attempt_at (Union[Unset, str]):
        feed_last_accepted_at (Union[Unset, str]):
        feed_accepted_count (Union[Unset, float]):
        feed_last_refused_at (Union[Unset, str]):
        feed_last_refused_code (Union[Unset, str]):
        feed_last_valid_at (Union[Unset, str]):
        feed_valid_count (Union[Unset, float]):
        late_fee_terms (Union[Unset, LateFeeTerms]):
        late_fee_terms_updated_at (Union[Unset, str]):
        early_payment_standing_offer (Union[Unset, EarlyPaymentStandingOffer]):
        late_fee_terms_attested_at (Union[Unset, str]):
        late_fee_terms_attestation_version (Union[Unset, str]):
    """

    id: str
    feed_readiness: Union[Unset, SetInvoiceFeedResultType0FeedReadiness] = UNSET
    buyer_org_id: Union[Unset, str] = UNSET
    buyer_name: Union[Unset, str] = UNSET
    supplier_org_id: Union[Unset, str] = UNSET
    supplier_name: Union[Unset, str] = UNSET
    invited_as_name: Union[Unset, str] = UNSET
    supplier_contact_email: Union[Unset, str] = UNSET
    status: Union[Unset, SetInvoiceFeedResultType0Status] = UNSET
    origin: Union[Unset, SetInvoiceFeedResultType0Origin] = UNSET
    questionnaire_requested: Union[Unset, bool] = UNSET
    questionnaire_template_id: Union[Unset, str] = UNSET
    questionnaire_template_version: Union[Unset, float] = UNSET
    fields: Union[Unset, List["QuestionnaireFieldDef"]] = UNSET
    responses: Union[Unset, List["QuestionnaireResponseItem"]] = UNSET
    created_at: Union[Unset, str] = UNSET
    invited_at: Union[Unset, str] = UNSET
    invite_bounce: Union[Unset, "InviteBounce"] = UNSET
    responded_at: Union[Unset, str] = UNSET
    reviewed_at: Union[Unset, str] = UNSET
    reviewed_by: Union[Unset, str] = UNSET
    rejection_reason: Union[Unset, str] = UNSET
    cloud_provider: Union[Unset, SetInvoiceFeedResultType0CloudProvider] = UNSET
    ai_provider: Union[Unset, SetInvoiceFeedResultType0AiProvider] = UNSET
    billing_currency: Union[Unset, str] = UNSET
    payment_currency: Union[Unset, str] = UNSET
    off_platform_invoices_recorded: Union[Unset, bool] = UNSET
    supplier_region: Union[Unset, "SupplierRegionRequest"] = UNSET
    accepted_region_name: Union[Unset, str] = UNSET
    accepted_region_matches_request: Union[Unset, bool] = UNSET
    invoice_feed_enabled: Union[Unset, bool] = UNSET
    invoice_feed_updated_at: Union[Unset, str] = UNSET
    invoice_feed_updated_by: Union[Unset, str] = UNSET
    comments_muted: Union[Unset, bool] = UNSET
    comments_muted_at: Union[Unset, str] = UNSET
    comments_muted_by: Union[Unset, str] = UNSET
    feed_last_attempt_at: Union[Unset, str] = UNSET
    feed_last_accepted_at: Union[Unset, str] = UNSET
    feed_accepted_count: Union[Unset, float] = UNSET
    feed_last_refused_at: Union[Unset, str] = UNSET
    feed_last_refused_code: Union[Unset, str] = UNSET
    feed_last_valid_at: Union[Unset, str] = UNSET
    feed_valid_count: Union[Unset, float] = UNSET
    late_fee_terms: Union[Unset, "LateFeeTerms"] = UNSET
    late_fee_terms_updated_at: Union[Unset, str] = UNSET
    early_payment_standing_offer: Union[Unset, "EarlyPaymentStandingOffer"] = UNSET
    late_fee_terms_attested_at: Union[Unset, str] = UNSET
    late_fee_terms_attestation_version: Union[Unset, str] = UNSET
    additional_properties: Dict[str, Any] = _attrs_field(init=False, factory=dict)

    def to_dict(self) -> Dict[str, Any]:
        id = self.id

        feed_readiness: Union[Unset, str] = UNSET
        if not isinstance(self.feed_readiness, Unset):
            feed_readiness = self.feed_readiness

        buyer_org_id = self.buyer_org_id

        buyer_name = self.buyer_name

        supplier_org_id = self.supplier_org_id

        supplier_name = self.supplier_name

        invited_as_name = self.invited_as_name

        supplier_contact_email = self.supplier_contact_email

        status: Union[Unset, str] = UNSET
        if not isinstance(self.status, Unset):
            status = self.status

        origin: Union[Unset, str] = UNSET
        if not isinstance(self.origin, Unset):
            origin = self.origin

        questionnaire_requested = self.questionnaire_requested

        questionnaire_template_id = self.questionnaire_template_id

        questionnaire_template_version = self.questionnaire_template_version

        fields: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.fields, Unset):
            fields = []
            for fields_item_data in self.fields:
                fields_item = fields_item_data.to_dict()
                fields.append(fields_item)

        responses: Union[Unset, List[Dict[str, Any]]] = UNSET
        if not isinstance(self.responses, Unset):
            responses = []
            for responses_item_data in self.responses:
                responses_item = responses_item_data.to_dict()
                responses.append(responses_item)

        created_at = self.created_at

        invited_at = self.invited_at

        invite_bounce: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.invite_bounce, Unset):
            invite_bounce = self.invite_bounce.to_dict()

        responded_at = self.responded_at

        reviewed_at = self.reviewed_at

        reviewed_by = self.reviewed_by

        rejection_reason = self.rejection_reason

        cloud_provider: Union[Unset, str] = UNSET
        if not isinstance(self.cloud_provider, Unset):
            cloud_provider = self.cloud_provider

        ai_provider: Union[Unset, str] = UNSET
        if not isinstance(self.ai_provider, Unset):
            ai_provider = self.ai_provider

        billing_currency = self.billing_currency

        payment_currency = self.payment_currency

        off_platform_invoices_recorded = self.off_platform_invoices_recorded

        supplier_region: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.supplier_region, Unset):
            supplier_region = self.supplier_region.to_dict()

        accepted_region_name = self.accepted_region_name

        accepted_region_matches_request = self.accepted_region_matches_request

        invoice_feed_enabled = self.invoice_feed_enabled

        invoice_feed_updated_at = self.invoice_feed_updated_at

        invoice_feed_updated_by = self.invoice_feed_updated_by

        comments_muted = self.comments_muted

        comments_muted_at = self.comments_muted_at

        comments_muted_by = self.comments_muted_by

        feed_last_attempt_at = self.feed_last_attempt_at

        feed_last_accepted_at = self.feed_last_accepted_at

        feed_accepted_count = self.feed_accepted_count

        feed_last_refused_at = self.feed_last_refused_at

        feed_last_refused_code = self.feed_last_refused_code

        feed_last_valid_at = self.feed_last_valid_at

        feed_valid_count = self.feed_valid_count

        late_fee_terms: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.late_fee_terms, Unset):
            late_fee_terms = self.late_fee_terms.to_dict()

        late_fee_terms_updated_at = self.late_fee_terms_updated_at

        early_payment_standing_offer: Union[Unset, Dict[str, Any]] = UNSET
        if not isinstance(self.early_payment_standing_offer, Unset):
            early_payment_standing_offer = self.early_payment_standing_offer.to_dict()

        late_fee_terms_attested_at = self.late_fee_terms_attested_at

        late_fee_terms_attestation_version = self.late_fee_terms_attestation_version

        field_dict: Dict[str, Any] = {}
        field_dict.update(self.additional_properties)
        field_dict.update(
            {
                "id": id,
            }
        )
        if feed_readiness is not UNSET:
            field_dict["feedReadiness"] = feed_readiness
        if buyer_org_id is not UNSET:
            field_dict["buyerOrgId"] = buyer_org_id
        if buyer_name is not UNSET:
            field_dict["buyerName"] = buyer_name
        if supplier_org_id is not UNSET:
            field_dict["supplierOrgId"] = supplier_org_id
        if supplier_name is not UNSET:
            field_dict["supplierName"] = supplier_name
        if invited_as_name is not UNSET:
            field_dict["invitedAsName"] = invited_as_name
        if supplier_contact_email is not UNSET:
            field_dict["supplierContactEmail"] = supplier_contact_email
        if status is not UNSET:
            field_dict["status"] = status
        if origin is not UNSET:
            field_dict["origin"] = origin
        if questionnaire_requested is not UNSET:
            field_dict["questionnaireRequested"] = questionnaire_requested
        if questionnaire_template_id is not UNSET:
            field_dict["questionnaireTemplateId"] = questionnaire_template_id
        if questionnaire_template_version is not UNSET:
            field_dict["questionnaireTemplateVersion"] = questionnaire_template_version
        if fields is not UNSET:
            field_dict["fields"] = fields
        if responses is not UNSET:
            field_dict["responses"] = responses
        if created_at is not UNSET:
            field_dict["createdAt"] = created_at
        if invited_at is not UNSET:
            field_dict["invitedAt"] = invited_at
        if invite_bounce is not UNSET:
            field_dict["inviteBounce"] = invite_bounce
        if responded_at is not UNSET:
            field_dict["respondedAt"] = responded_at
        if reviewed_at is not UNSET:
            field_dict["reviewedAt"] = reviewed_at
        if reviewed_by is not UNSET:
            field_dict["reviewedBy"] = reviewed_by
        if rejection_reason is not UNSET:
            field_dict["rejectionReason"] = rejection_reason
        if cloud_provider is not UNSET:
            field_dict["cloudProvider"] = cloud_provider
        if ai_provider is not UNSET:
            field_dict["aiProvider"] = ai_provider
        if billing_currency is not UNSET:
            field_dict["billingCurrency"] = billing_currency
        if payment_currency is not UNSET:
            field_dict["paymentCurrency"] = payment_currency
        if off_platform_invoices_recorded is not UNSET:
            field_dict["offPlatformInvoicesRecorded"] = off_platform_invoices_recorded
        if supplier_region is not UNSET:
            field_dict["supplierRegion"] = supplier_region
        if accepted_region_name is not UNSET:
            field_dict["acceptedRegionName"] = accepted_region_name
        if accepted_region_matches_request is not UNSET:
            field_dict["acceptedRegionMatchesRequest"] = accepted_region_matches_request
        if invoice_feed_enabled is not UNSET:
            field_dict["invoiceFeedEnabled"] = invoice_feed_enabled
        if invoice_feed_updated_at is not UNSET:
            field_dict["invoiceFeedUpdatedAt"] = invoice_feed_updated_at
        if invoice_feed_updated_by is not UNSET:
            field_dict["invoiceFeedUpdatedBy"] = invoice_feed_updated_by
        if comments_muted is not UNSET:
            field_dict["commentsMuted"] = comments_muted
        if comments_muted_at is not UNSET:
            field_dict["commentsMutedAt"] = comments_muted_at
        if comments_muted_by is not UNSET:
            field_dict["commentsMutedBy"] = comments_muted_by
        if feed_last_attempt_at is not UNSET:
            field_dict["feedLastAttemptAt"] = feed_last_attempt_at
        if feed_last_accepted_at is not UNSET:
            field_dict["feedLastAcceptedAt"] = feed_last_accepted_at
        if feed_accepted_count is not UNSET:
            field_dict["feedAcceptedCount"] = feed_accepted_count
        if feed_last_refused_at is not UNSET:
            field_dict["feedLastRefusedAt"] = feed_last_refused_at
        if feed_last_refused_code is not UNSET:
            field_dict["feedLastRefusedCode"] = feed_last_refused_code
        if feed_last_valid_at is not UNSET:
            field_dict["feedLastValidAt"] = feed_last_valid_at
        if feed_valid_count is not UNSET:
            field_dict["feedValidCount"] = feed_valid_count
        if late_fee_terms is not UNSET:
            field_dict["lateFeeTerms"] = late_fee_terms
        if late_fee_terms_updated_at is not UNSET:
            field_dict["lateFeeTermsUpdatedAt"] = late_fee_terms_updated_at
        if early_payment_standing_offer is not UNSET:
            field_dict["earlyPaymentStandingOffer"] = early_payment_standing_offer
        if late_fee_terms_attested_at is not UNSET:
            field_dict["lateFeeTermsAttestedAt"] = late_fee_terms_attested_at
        if late_fee_terms_attestation_version is not UNSET:
            field_dict["lateFeeTermsAttestationVersion"] = (
                late_fee_terms_attestation_version
            )

        return field_dict

    @classmethod
    def from_dict(cls: Type[T], src_dict: Dict[str, Any]) -> T:
        from ..models.early_payment_standing_offer import EarlyPaymentStandingOffer
        from ..models.invite_bounce import InviteBounce
        from ..models.late_fee_terms import LateFeeTerms
        from ..models.questionnaire_field_def import QuestionnaireFieldDef
        from ..models.questionnaire_response_item import QuestionnaireResponseItem
        from ..models.supplier_region_request import SupplierRegionRequest

        d = src_dict.copy()
        id = d.pop("id")

        _feed_readiness = d.pop("feedReadiness", UNSET)
        feed_readiness: Union[Unset, SetInvoiceFeedResultType0FeedReadiness]
        if isinstance(_feed_readiness, Unset):
            feed_readiness = UNSET
        else:
            feed_readiness = check_set_invoice_feed_result_type_0_feed_readiness(
                _feed_readiness
            )

        buyer_org_id = d.pop("buyerOrgId", UNSET)

        buyer_name = d.pop("buyerName", UNSET)

        supplier_org_id = d.pop("supplierOrgId", UNSET)

        supplier_name = d.pop("supplierName", UNSET)

        invited_as_name = d.pop("invitedAsName", UNSET)

        supplier_contact_email = d.pop("supplierContactEmail", UNSET)

        _status = d.pop("status", UNSET)
        status: Union[Unset, SetInvoiceFeedResultType0Status]
        if isinstance(_status, Unset):
            status = UNSET
        else:
            status = check_set_invoice_feed_result_type_0_status(_status)

        _origin = d.pop("origin", UNSET)
        origin: Union[Unset, SetInvoiceFeedResultType0Origin]
        if isinstance(_origin, Unset):
            origin = UNSET
        else:
            origin = check_set_invoice_feed_result_type_0_origin(_origin)

        questionnaire_requested = d.pop("questionnaireRequested", UNSET)

        questionnaire_template_id = d.pop("questionnaireTemplateId", UNSET)

        questionnaire_template_version = d.pop("questionnaireTemplateVersion", UNSET)

        fields = []
        _fields = d.pop("fields", UNSET)
        for fields_item_data in _fields or []:
            fields_item = QuestionnaireFieldDef.from_dict(fields_item_data)

            fields.append(fields_item)

        responses = []
        _responses = d.pop("responses", UNSET)
        for responses_item_data in _responses or []:
            responses_item = QuestionnaireResponseItem.from_dict(responses_item_data)

            responses.append(responses_item)

        created_at = d.pop("createdAt", UNSET)

        invited_at = d.pop("invitedAt", UNSET)

        _invite_bounce = d.pop("inviteBounce", UNSET)
        invite_bounce: Union[Unset, InviteBounce]
        if isinstance(_invite_bounce, Unset):
            invite_bounce = UNSET
        else:
            invite_bounce = InviteBounce.from_dict(_invite_bounce)

        responded_at = d.pop("respondedAt", UNSET)

        reviewed_at = d.pop("reviewedAt", UNSET)

        reviewed_by = d.pop("reviewedBy", UNSET)

        rejection_reason = d.pop("rejectionReason", UNSET)

        _cloud_provider = d.pop("cloudProvider", UNSET)
        cloud_provider: Union[Unset, SetInvoiceFeedResultType0CloudProvider]
        if isinstance(_cloud_provider, Unset):
            cloud_provider = UNSET
        else:
            cloud_provider = check_set_invoice_feed_result_type_0_cloud_provider(
                _cloud_provider
            )

        _ai_provider = d.pop("aiProvider", UNSET)
        ai_provider: Union[Unset, SetInvoiceFeedResultType0AiProvider]
        if isinstance(_ai_provider, Unset):
            ai_provider = UNSET
        else:
            ai_provider = check_set_invoice_feed_result_type_0_ai_provider(_ai_provider)

        billing_currency = d.pop("billingCurrency", UNSET)

        payment_currency = d.pop("paymentCurrency", UNSET)

        off_platform_invoices_recorded = d.pop("offPlatformInvoicesRecorded", UNSET)

        _supplier_region = d.pop("supplierRegion", UNSET)
        supplier_region: Union[Unset, SupplierRegionRequest]
        if isinstance(_supplier_region, Unset):
            supplier_region = UNSET
        else:
            supplier_region = SupplierRegionRequest.from_dict(_supplier_region)

        accepted_region_name = d.pop("acceptedRegionName", UNSET)

        accepted_region_matches_request = d.pop("acceptedRegionMatchesRequest", UNSET)

        invoice_feed_enabled = d.pop("invoiceFeedEnabled", UNSET)

        invoice_feed_updated_at = d.pop("invoiceFeedUpdatedAt", UNSET)

        invoice_feed_updated_by = d.pop("invoiceFeedUpdatedBy", UNSET)

        comments_muted = d.pop("commentsMuted", UNSET)

        comments_muted_at = d.pop("commentsMutedAt", UNSET)

        comments_muted_by = d.pop("commentsMutedBy", UNSET)

        feed_last_attempt_at = d.pop("feedLastAttemptAt", UNSET)

        feed_last_accepted_at = d.pop("feedLastAcceptedAt", UNSET)

        feed_accepted_count = d.pop("feedAcceptedCount", UNSET)

        feed_last_refused_at = d.pop("feedLastRefusedAt", UNSET)

        feed_last_refused_code = d.pop("feedLastRefusedCode", UNSET)

        feed_last_valid_at = d.pop("feedLastValidAt", UNSET)

        feed_valid_count = d.pop("feedValidCount", UNSET)

        _late_fee_terms = d.pop("lateFeeTerms", UNSET)
        late_fee_terms: Union[Unset, LateFeeTerms]
        if isinstance(_late_fee_terms, Unset):
            late_fee_terms = UNSET
        else:
            late_fee_terms = LateFeeTerms.from_dict(_late_fee_terms)

        late_fee_terms_updated_at = d.pop("lateFeeTermsUpdatedAt", UNSET)

        _early_payment_standing_offer = d.pop("earlyPaymentStandingOffer", UNSET)
        early_payment_standing_offer: Union[Unset, EarlyPaymentStandingOffer]
        if isinstance(_early_payment_standing_offer, Unset):
            early_payment_standing_offer = UNSET
        else:
            early_payment_standing_offer = EarlyPaymentStandingOffer.from_dict(
                _early_payment_standing_offer
            )

        late_fee_terms_attested_at = d.pop("lateFeeTermsAttestedAt", UNSET)

        late_fee_terms_attestation_version = d.pop(
            "lateFeeTermsAttestationVersion", UNSET
        )

        set_invoice_feed_result_type_0 = cls(
            id=id,
            feed_readiness=feed_readiness,
            buyer_org_id=buyer_org_id,
            buyer_name=buyer_name,
            supplier_org_id=supplier_org_id,
            supplier_name=supplier_name,
            invited_as_name=invited_as_name,
            supplier_contact_email=supplier_contact_email,
            status=status,
            origin=origin,
            questionnaire_requested=questionnaire_requested,
            questionnaire_template_id=questionnaire_template_id,
            questionnaire_template_version=questionnaire_template_version,
            fields=fields,
            responses=responses,
            created_at=created_at,
            invited_at=invited_at,
            invite_bounce=invite_bounce,
            responded_at=responded_at,
            reviewed_at=reviewed_at,
            reviewed_by=reviewed_by,
            rejection_reason=rejection_reason,
            cloud_provider=cloud_provider,
            ai_provider=ai_provider,
            billing_currency=billing_currency,
            payment_currency=payment_currency,
            off_platform_invoices_recorded=off_platform_invoices_recorded,
            supplier_region=supplier_region,
            accepted_region_name=accepted_region_name,
            accepted_region_matches_request=accepted_region_matches_request,
            invoice_feed_enabled=invoice_feed_enabled,
            invoice_feed_updated_at=invoice_feed_updated_at,
            invoice_feed_updated_by=invoice_feed_updated_by,
            comments_muted=comments_muted,
            comments_muted_at=comments_muted_at,
            comments_muted_by=comments_muted_by,
            feed_last_attempt_at=feed_last_attempt_at,
            feed_last_accepted_at=feed_last_accepted_at,
            feed_accepted_count=feed_accepted_count,
            feed_last_refused_at=feed_last_refused_at,
            feed_last_refused_code=feed_last_refused_code,
            feed_last_valid_at=feed_last_valid_at,
            feed_valid_count=feed_valid_count,
            late_fee_terms=late_fee_terms,
            late_fee_terms_updated_at=late_fee_terms_updated_at,
            early_payment_standing_offer=early_payment_standing_offer,
            late_fee_terms_attested_at=late_fee_terms_attested_at,
            late_fee_terms_attestation_version=late_fee_terms_attestation_version,
        )

        set_invoice_feed_result_type_0.additional_properties = d
        return set_invoice_feed_result_type_0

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
