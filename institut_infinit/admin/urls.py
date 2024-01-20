from django.urls import path
from .views import custom_login, dashboard

urlpatterns = [
    path('login/', custom_login, name='admin-login'),
    path('dashboard/', dashboard, name='admin-dashboard'),
]
