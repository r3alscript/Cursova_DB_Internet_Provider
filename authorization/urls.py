from django.urls import path
from . import views
from .views import get_balance

urlpatterns = [
    path('login/', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),
    path('logout/', views.logout_view, name='logout'),
    path("api/balance/", get_balance, name="api-balance"),
    path("change-password/", views.change_password_view, name="change-password"),
]