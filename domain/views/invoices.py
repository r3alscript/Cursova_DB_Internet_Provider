from django.shortcuts import render
from django.contrib.auth.decorators import login_required

@login_required(login_url='/auth/login/')
def invoices_view(request):
    return render(request, 'invoices/invoices.html')
