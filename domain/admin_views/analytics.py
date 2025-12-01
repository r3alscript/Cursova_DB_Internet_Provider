from django.contrib.admin.views.decorators import staff_member_required
from django.shortcuts import render
from domain.models import Contract, Ticket

@staff_member_required
def analytics_view(request):
    paid = Contract.objects.filter(is_paid=True).count()
    unpaid = Contract.objects.filter(is_paid=False).count()

    open_tickets = Ticket.objects.filter(status="open").count()
    closed_tickets = Ticket.objects.filter(status="closed").count()

    context = {
        "paid": paid,
        "unpaid": unpaid,
        "open_tickets": open_tickets,
        "closed_tickets": closed_tickets,
    }

    return render(request, "admin/analytics.html", context)
