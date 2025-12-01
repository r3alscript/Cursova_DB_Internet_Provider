from django.contrib import admin
from domain.models.address import Address
from domain.models.contract import Contract
from domain.models.equipment import Equipment
from domain.models.invoice import Invoice
from domain.models.payment import Payment
from domain.models.tariff import Tariff
from domain.models.ticket import Ticket
from django.urls import reverse
from django.utils.html import format_html

@admin.register(Address)
class AddressAdmin(admin.ModelAdmin):
    list_display = ("city", "street", "house", "apt", "customer")
    search_fields = ("city", "street", "house", "apt")
    list_filter = ("city",)


@admin.register(Tariff)
class TariffAdmin(admin.ModelAdmin):
    list_display = ("name", "type", "price", "speed_mbps", "is_active")
    list_filter = ("type", "is_active")
    search_fields = ("name",)


@admin.register(Contract)
class ContractAdmin(admin.ModelAdmin):
    list_display = ("id", "customer", "tariff", "status", "start_date", "end_date", "address")
    list_filter = ("status", "tariff")
    search_fields = ("customer__full_name", "tariff__name", "address__city")


@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    list_display = ("id", "contract", "type", "model", "serial", "issued_at", "returned_at", "is_working")
    list_filter = ("type", "is_working")
    search_fields = ("serial", "model")


@admin.register(Invoice)
class InvoiceAdmin(admin.ModelAdmin):
    list_display = ("id", "contract", "periodMonth", "periodYear", "amount", "status", "created_at")
    list_filter = ("status", "periodYear")
    search_fields = ("contract__id", "periodMonth", "periodYear")


@admin.register(Payment)
class PaymentAdmin(admin.ModelAdmin):
    list_display = ("id", "invoice", "amount", "method", "paid_at")
    list_filter = ("method",)
    search_fields = ("invoice__id",)


@admin.register(Ticket)
class TicketAdmin(admin.ModelAdmin):
    list_display = ("id", "customer", "contract", "topic", "status", "created_at")
    list_filter = ("status",)
    search_fields = ("topic", "customer__full_name", "contract__id")

class CustomAdminSite(admin.AdminSite):
    site_header = "Інтернет-провайдер — Адмін панель"

    def each_context(self, request):
        ctx = super().each_context(request)
        ctx["analytics_url"] = reverse("admin_analytics")
        return ctx

admin_site = CustomAdminSite()