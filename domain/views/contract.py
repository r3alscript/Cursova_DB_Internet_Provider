from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from dateutil.relativedelta import relativedelta
from decimal import Decimal

from domain.models.contract import Contract
from domain.models.ticket import Ticket
from domain.models.tariff import Tariff
from domain.models.address import Address
from domain.models.invoice import Invoice
from domain.models.payment import Payment
from domain.models.equipment import Equipment
from authorization.models import Customer


@login_required
def my_connections(request):
    user = request.user
    customer = user.customer

    selected_tariff = request.GET.get("tariff", "")

    base_date = timezone.now().date()
    pay_until_options = []

    for i in range(1, 13):
        d = base_date + relativedelta(months=i)
        pay_until_options.append({
            "months": i,
            "date": d,
            "label": d.strftime("До %d.%m.%Y")
        })

    if request.method == "POST":
        action = request.POST.get("action")

        if action == "create_ticket":
            contract = get_object_or_404(
                Contract,
                id=request.POST["contract_id"],
                customer=user
            )
            Ticket.objects.create(
                customer=user,
                contract=contract,
                topic=request.POST["topic"],
                text=request.POST["text"]
            )
            return redirect("my_connections")

        if action == "edit_ticket":
            t = get_object_or_404(
                Ticket,
                id=request.POST["ticket_id"],
                customer=user
            )
            t.topic = request.POST["topic"]
            t.text = request.POST["text"]
            t.save()
            return redirect("my_connections")

        if action == "delete_ticket":
            t = get_object_or_404(
                Ticket,
                id=request.POST["ticket_id"],
                customer=user
            )
            t.delete()
            return redirect("my_connections")

        if action == "create_contract":
            tariff = get_object_or_404(Tariff, id=request.POST["tariff_id"])

            address_id = request.POST.get("address_id")
            city = request.POST.get("city")
            street = request.POST.get("street")
            house = request.POST.get("house")
            apt = request.POST.get("apt")

            if address_id:
                address = Address.objects.get(id=address_id, customer=user)
            else:
                if not city or not street:
                    return redirect("my_connections")

                if (house and apt) or (not house and not apt):
                    return redirect("my_connections")

                address = Address.objects.create(
                    customer=user,
                    city=city,
                    street=street,
                    house=house if house else "—",
                    apt=apt if apt else "—"
                )

            months = int(request.POST["pay_until"])
            total_amount = tariff.price * months
            end_date = base_date + relativedelta(months=months)

            contract = Contract.objects.create(
                customer=user,
                tariff=tariff,
                address=address,
                start_date=base_date,
                end_date=end_date,
                status="active"
            )
            
            equipment_id = request.POST.get("equipment_id")
            if equipment_id:
                eq = Equipment.objects.get(id=equipment_id)
                eq.contract = contract
                eq.save()

            invoice = Invoice.objects.create(
                contract=contract,
                periodMonth=end_date.month,
                periodYear=end_date.year,
                amount=total_amount,
                status="unpaid"
            )

            if customer.balance >= total_amount:
                customer.balance -= Decimal(total_amount)
                customer.save()

                Payment.objects.create(
                    invoice=invoice,
                    amount=total_amount,
                    method="balance"
                )

                invoice.status = "paid"
                invoice.save()
                contract.status = "active"
                contract.save()
            else:
                contract.status = "paused"
                contract.save()

            return redirect("my_connections")

    contracts = Contract.objects.filter(customer=user).exclude(status="closed")
    active = contracts.filter(status="active")
    paused = contracts.filter(status="paused")
    open_tickets = Ticket.objects.filter(customer=user, status="open").order_by("-created_at")

    return render(request, "contract/my_connections.html", {
        "active_contracts": active,
        "paused_contracts": paused,
        "open_tickets": open_tickets,
        "tariffs": Tariff.objects.filter(is_active=True),
        "addresses": Address.objects.filter(customer=user),
        "pay_until_options": pay_until_options,
        "selected_tariff": selected_tariff,
        "equipment": Equipment.objects.filter(contract__isnull=True, is_working=True),
    })
    
@login_required
def pay_for_contract(request):
    contract_id = request.GET.get("contract_id")

    contract = get_object_or_404(
        Contract,
        id=contract_id,
        customer=request.user
    )

    invoice = (
        Invoice.objects
        .filter(contract=contract, status="unpaid")
        .order_by("-created_at")
        .first()
    )

    if not invoice:
        return redirect("my_connections")

    customer = request.user.customer

    if customer.balance < invoice.amount:
        from django.contrib import messages
        messages.error(request, "Недостатньо коштів на балансі для оплати.")
        return redirect("my_connections")

    customer.balance -= invoice.amount
    customer.save()

    Payment.objects.create(
        invoice=invoice,
        amount=invoice.amount,
        method="balance"
    )

    invoice.status = "paid"
    invoice.save()

    contract.status = "active"
    contract.save()

    from django.contrib import messages
    messages.success(request, "Оплата успішна! Підключення активовано.")

    return redirect("my_connections")

