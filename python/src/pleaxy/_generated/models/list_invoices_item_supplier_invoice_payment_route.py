from typing import Literal, cast

ListInvoicesItemSupplierInvoicePaymentRoute = Literal["erp", "pleaxy"]

LIST_INVOICES_ITEM_SUPPLIER_INVOICE_PAYMENT_ROUTE_VALUES: set[
    ListInvoicesItemSupplierInvoicePaymentRoute
] = {
    "erp",
    "pleaxy",
}


def check_list_invoices_item_supplier_invoice_payment_route(
    value: str,
) -> ListInvoicesItemSupplierInvoicePaymentRoute:
    if value in LIST_INVOICES_ITEM_SUPPLIER_INVOICE_PAYMENT_ROUTE_VALUES:
        return cast(ListInvoicesItemSupplierInvoicePaymentRoute, value)
    raise TypeError(
        f"Unexpected value {value!r}. Expected one of {LIST_INVOICES_ITEM_SUPPLIER_INVOICE_PAYMENT_ROUTE_VALUES!r}"
    )
