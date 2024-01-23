from django.urls import path
from .views import *

urlpatterns = [
    path('', custom_login, name='admin-login'),
    path('logout/', custom_logout, name='admin-logout'),
    path('infos/', edit_infos, name='admin-infos'),
    path('products/', products, name='admin-products'),
    path('invoices/', invoices, name='admin-invoices'),
    path('invoices/<int:invoice_id>/view/', view_invoice, name='view_invoice'),
    path('sitemanagement/', sitemanagement, name='admin-sitemanagement'),
]
