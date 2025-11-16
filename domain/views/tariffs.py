from django.shortcuts import render
from domain.models.tariff import Tariff


def tariffs_view(request):
    apartment_tariffs = Tariff.objects.filter(type="apartment", is_active=True)
    private_tariffs = Tariff.objects.filter(type="private", is_active=True)
    business_tariffs = Tariff.objects.filter(type="business", is_active=True)

    return render(request, "tariffs/tariffs.html", {
        "apartment_tariffs": apartment_tariffs,
        "private_tariffs": private_tariffs,
        "business_tariffs": business_tariffs,
    })
