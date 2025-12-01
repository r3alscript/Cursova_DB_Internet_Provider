from django.contrib import admin
from django.urls import path, include
from domain.admin_views.analytics import analytics_view

urlpatterns = [
    path('admin/analytics/', analytics_view, name='admin_analytics'),
    path('admin/', admin.site.urls),
    path('', include('main.urls')),
    path('auth/', include('authorization.urls')),
    path('domain/', include('domain.urls')),
]
