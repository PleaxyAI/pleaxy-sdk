"""The quickstart on pleaxy.ai/sdks. Type-checked in CI (mypy), so it can't drift from the SDK."""

import os

import pleaxy
from pleaxy.models import CreatePurchaseOrderInput, LineItemInput

client = pleaxy.Client(
    api_key=os.environ["PLEAXY_API_KEY"],
    workspace_id=os.environ["PLEAXY_WORKSPACE_ID"],
)

try:
    po = client.purchase_orders.create_purchase_order(
        body=CreatePurchaseOrderInput(
            supplier="Northgate Steel",
            supplier_contact_email="orders@northgate-steel.example",
            line_items=[
                LineItemInput(
                    scope_type="custom",
                    name="Hot-rolled steel plate, 10 mm",
                    rule_type="quantity",
                    line_type="goods",
                    unit="t",
                    unit_price=920,
                    qty=20,
                    nte_amount=0,
                    payment_terms="Net 30",
                    valid_from="2026-01-01",
                    valid_until="2026-12-31",
                )
            ],
        )
    )
    print(po.id, po.status)
except pleaxy.PleaxyError as err:
    print(err.status, err.code, err)
