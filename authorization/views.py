from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from .forms import RegisterForm
from .models import Customer
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse

def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            full_name = form.cleaned_data["full_name"]
            email = form.cleaned_data["email"]
            phone = form.cleaned_data["phone"]
            password = form.cleaned_data["password"]

            if User.objects.filter(email=email).exists():
                messages.error(request, "Користувач з таким email вже існує.")
                return redirect("register")

            user = User.objects.create_user(
                username=email,
                email=email,
                password=password
            )

            Customer.objects.create(
                user=user,
                full_name=full_name,
                phone=phone
            )

            messages.success(request, "Реєстрація успішна! Увійдіть у свій акаунт.")
            return redirect("login")
    else:
        form = RegisterForm()

    return render(request, "authorization/register.html", {"form": form})


def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        try:
            user = User.objects.get(email=email)
        except User.DoesNotExist:
            messages.error(request, "Невірний email або пароль.")
            return redirect("login")

        auth_user = authenticate(request, username=user.username, password=password)

        if auth_user is not None:
            login(request, auth_user)
            next_url = request.GET.get("next")
            return redirect(next_url if next_url else "home")

        messages.error(request, "Невірний email або пароль.")
        return redirect("login")

    return render(request, "authorization/login.html")


def logout_view(request):
    logout(request)
    return redirect("home")

@login_required
def get_balance(request):
    try:
        customer = request.user.customer
        balance = customer.balance
    except Customer.DoesNotExist:
        balance = 0

    return JsonResponse({"balance": balance})


@login_required
def change_password_view(request):
    if request.method == "POST":
        old_password = request.POST.get("old_password")
        new_password = request.POST.get("new_password")
        new_password_confirm = request.POST.get("new_password_confirm")

        if not request.user.check_password(old_password):
            messages.error(request, "Старий пароль введено неправильно.")
            return redirect("cabinet")

        if new_password != new_password_confirm:
            messages.error(request, "Нові паролі не співпадають.")
            return redirect("cabinet")

        if old_password == new_password:
            messages.error(request, "Новий пароль не може бути таким же, як старий.")
            return redirect("cabinet")

        request.user.set_password(new_password)
        request.user.save()

        messages.success(request, "Пароль успішно змінено. Увійдіть знову.")
        return redirect("login")

    return redirect("cabinet")