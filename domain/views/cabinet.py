from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from domain.models.contract import Contract
from domain.models.invoice import Invoice


@login_required(login_url='/auth/login/')
def cabinet_view(request):
    customer = request.user.customer

    primary_contract = (
        Contract.objects.filter(customer=request.user, status="active").first()
        or Contract.objects.filter(customer=request.user, status="paused").first()
        or Contract.objects.filter(customer=request.user).first()
    )

    invoices = (
        Invoice.objects
        .filter(contract__customer=request.user)
        .select_related("contract")
        .prefetch_related("payments")
        .order_by("-created_at")
    )

    return render(request, "cabinet/cabinet.html", {
        "customer": customer,                
        "primary_contract": primary_contract,
        "invoices": invoices,
    })
