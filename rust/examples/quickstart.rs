//! The quickstart on pleaxy.ai/sdks. Built in CI (cargo build --examples), so it can't drift from the SDK.
use pleaxy::models::{line_item_input, CreatePurchaseOrderInput, LineItemInput};

#[tokio::main]
async fn main() -> Result<(), Box<dyn std::error::Error>> {
    let client = pleaxy::Client::builder()
        .api_key(std::env::var("PLEAXY_API_KEY")?)
        .workspace_id(std::env::var("PLEAXY_WORKSPACE_ID")?)
        .build()?;

    let mut line = LineItemInput::new(
        line_item_input::ScopeType::Custom,
        "Hot-rolled steel plate, 10 mm".into(),
        line_item_input::RuleType::Quantity,
        "t".into(),
        920.0,
        20.0,
        0.0,
        "2026-01-01".into(),
        "2026-12-31".into(),
    );
    line.line_type = Some(line_item_input::LineType::Goods);
    line.payment_terms = Some("Net 30".into());

    let mut input = CreatePurchaseOrderInput::new("Northgate Steel".into(), vec![line]);
    input.supplier_contact_email = Some("orders@northgate-steel.example".into());

    match client
        .purchase_orders()
        .create_purchase_order(input, None)
        .await
    {
        Ok(po) => println!("{} {:?}", po.id, po.status),
        Err(err) => match pleaxy::api_error(&err) {
            Some(api) => eprintln!("{} {:?}: {}", api.status, api.code, api.message),
            None => return Err(err.into()),
        },
    }
    Ok(())
}
