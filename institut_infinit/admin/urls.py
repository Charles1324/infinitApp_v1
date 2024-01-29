from django.urls import path
from .views import custom_login, custom_logout, dashboard, sitemanagement

urlpatterns = [
    path('', custom_login, name='admin-login'),
    path('logout/', custom_logout, name='admin-logout'), 
    path('dashboard/', dashboard, name='admin-dashboard'),
    path('sitemanagement/', sitemanagement, name='admin-sitemanagement'),
]
