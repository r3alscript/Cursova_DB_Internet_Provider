from django.urls import path
from domain.views import cabinet, contract, invoices, tickets, tariffs

urlpatterns = [
    path('cabinet/', cabinet.cabinet_view, name='cabinet'),
    path('contracts/', contract.my_connections, name='my_connections'),
    path('invoices/', invoices.invoices_view, name='invoices'),
    path('tickets/', tickets.tickets_view, name='tickets'),
    path('tariffs/', tariffs.tariffs_view, name='tariffs'),
    path("pay/", contract.pay_for_contract, name="pay_for_contract"),
]
