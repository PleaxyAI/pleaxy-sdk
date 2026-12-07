package ai.pleaxy.examples;

import ai.pleaxy.PleaxyClient;
import ai.pleaxy.client.ApiException;
import ai.pleaxy.model.CreatePurchaseOrderInput;
import ai.pleaxy.model.LineItemInput;
import ai.pleaxy.model.PurchaseOrder;
import java.util.List;

/** The quickstart on pleaxy.ai/sdks. Compiled with the SDK, so it can't drift from it. */
public final class Quickstart {
  private Quickstart() {}

  public static void main(String[] args) {
    PleaxyClient client = PleaxyClient.builder()
        .apiKey(System.getenv("PLEAXY_API_KEY"))
        .workspaceId(System.getenv("PLEAXY_WORKSPACE_ID"))
        .build();

    try {
      PurchaseOrder po = client.purchaseOrders().createPurchaseOrder(new CreatePurchaseOrderInput()
          .supplier("Northgate Steel")
          .supplierContactEmail("orders@northgate-steel.example")
          .lineItems(List.of(new LineItemInput()
              .scopeType(LineItemInput.ScopeTypeEnum.CUSTOM)
              .name("Hot-rolled steel plate, 10 mm")
              .ruleType(LineItemInput.RuleTypeEnum.QUANTITY)
              .lineType(LineItemInput.LineTypeEnum.GOODS)
              .unit("t")
              .unitPrice(920.0)
              .qty(20.0)
              .nteAmount(0.0)
              .paymentTerms("Net 30")
              .validFrom("2026-01-01")
              .validUntil("2026-12-31"))), null);
      System.out.println(po.getId() + " " + po.getStatus());
    } catch (ApiException e) {
      System.err.println(e.getCode() + " " + client.error(e).map(err -> err.getCode() + ": " + err.getMessage()).orElse(e.getMessage()));
    }
  }
}
