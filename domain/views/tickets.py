from django.shortcuts import render
from django.contrib.auth.decorators import login_required

from domain.models.ticket import Ticket
from domain.models.contract import Contract


@login_required(login_url='/auth/login/')
def tickets_view(request):
    user = request.user

    status_filter = request.GET.get("status", "all")

    if status_filter == "open":
        tickets = Ticket.objects.filter(customer=user, status="open").order_by("-created_at")
    elif status_filter == "in_progress":
        tickets = Ticket.objects.filter(customer=user, status="in_progress").order_by("-created_at")
    elif status_filter == "closed":
        tickets = Ticket.objects.filter(customer=user, status="closed").order_by("-created_at")
    else:
        tickets = Ticket.objects.filter(customer=user).order_by("-created_at")

    return render(request, "tickets/tickets.html", {
        "tickets": tickets,
        "status_filter": status_filter,
    })
