from django.urls import path
from .views import *

urlpatterns = [
    # login/logout
    path('', custom_login, name='admin-login'),
    path('logout/', custom_logout, name='admin-logout'),
    # infos de la compagnie
    path('infos/', edit_infos, name='admin-infos'),
    # products
    path('products/', products, name='admin-products'),
    path('products/toggle_prod_visibility/<int:product_id>/', toggle_product_visibility, name='toggle_product_visibility'),
    path('products/toggle_serv_visibility/<int:service_id>/', toggle_service_visibility, name='toggle_service_visibility'),
    path('products/get_products_json/', get_products_json, name='get_products_json'),
    # carte cadeau
    path('giftcards/', giftcards, name='admin-giftcards'),
    path('giftcards/<int:giftcard_id>/view/', view_giftcard, name='view_giftcard'),
    # accounts
    path('accounts/', accounts, name='admin-accounts'),
    # invoices
    path('invoices/', invoices, name='admin-invoices'),
    path('invoices/<int:invoice_id>/view/', view_invoice, name='view_invoice'),
    # website management
    path('sitemanagement/', sitemanagement, name='admin-sitemanagement'),
    # fournisseurs
    path('suppliers/', suppliers, name='admin-suppliers'),
]
