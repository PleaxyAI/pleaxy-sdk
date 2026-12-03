// The quickstart on pleaxy.ai/sdks. Type-checked in CI (npm run typecheck), so it can't drift from the SDK.
import { Pleaxy, PleaxyError } from "../src/index.ts";

const pleaxy = new Pleaxy({
  apiKey: process.env.PLEAXY_API_KEY,
  workspaceId: process.env.PLEAXY_WORKSPACE_ID!,
});

try {
  const po = await pleaxy.purchaseOrders.createPurchaseOrder({
    supplier: "Northgate Steel",
    supplierContactEmail: "orders@northgate-steel.example",
    lineItems: [
      {
        scopeType: "custom",
        name: "Hot-rolled steel plate, 10 mm",
        ruleType: "quantity",
        lineType: "goods",
        unit: "t",
        unitPrice: 920,
        qty: 20,
        nteAmount: 0,
        paymentTerms: "Net 30",
        validFrom: "2026-01-01",
        validUntil: "2026-12-31",
      },
    ],
  });
  console.log(po.id, po.status);
} catch (err) {
  if (err instanceof PleaxyError) console.error(err.status, err.code, err.message);
  else throw err;
}
