# The quickstart on pleaxy.ai/sdks. Loaded in CI (rake examples) with PLEAXY_DRY_RUN set, so it can't drift from the SDK.
require 'pleaxy'

client = Pleaxy::Client.new(
  api_key: ENV.fetch('PLEAXY_API_KEY', 'dry-run.key'),
  workspace_id: ENV.fetch('PLEAXY_WORKSPACE_ID', 'dry-run')
)

input = Pleaxy::CreatePurchaseOrderInput.new(
  supplier: 'Northgate Steel',
  supplier_contact_email: 'orders@northgate-steel.example',
  line_items: [
    Pleaxy::LineItemInput.new(
      scope_type: 'custom',
      name: 'Hot-rolled steel plate, 10 mm',
      rule_type: 'quantity',
      line_type: 'goods',
      unit: 't',
      unit_price: 920,
      qty: 20,
      nte_amount: 0,
      payment_terms: 'Net 30',
      valid_from: '2026-01-01',
      valid_until: '2026-12-31'
    )
  ]
)

if ENV['PLEAXY_DRY_RUN']
  raise 'no create_purchase_order' unless client.purchase_orders.respond_to?(:create_purchase_order)
else
  begin
    po = client.purchase_orders.create_purchase_order(input)
    puts "#{po.id} #{po.status}"
  rescue Pleaxy::ApiError => e
    error = Pleaxy::Client.error(e)
    warn "#{e.code} #{error&.dig(:code)}: #{error&.dig(:message)}"
  end
end
