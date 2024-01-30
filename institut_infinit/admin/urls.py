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
    # giftcards
    path('giftcards/', giftcards, name='admin-giftcards'),
    path('giftcards/<int:giftcard_id>/view/', view_giftcard, name='view_giftcard'),
    path('giftcards/add_giftcard/', add_giftcard, name='add_giftcard'),

    # users
    path('users/', users, name='admin-users'),
    path('users/<int:id>/view/', view_user, name='view_user'),
    path('users/toggle_user_visibility/<int:id>/', toggle_user_visibility, name='toggle_user_visibility'),
    # employes
    path('employees/', employees, name='admin-employee'),
    path('employees/<int:id>/view/', view_employee, name='view_employee'),
    path('employees/<int:id>/edit/', edit_employee, name='edit_employee'),
    path('employees/remove_employee/<int:id>/', remove_employee, name='remove_employee'),
    path('employees/add_employee/<int:id>/', add_employee, name='add_employee'),
    # invoices
    path('invoices/', invoices, name='admin-invoices'),
    path('invoices/<int:invoice_id>/view/', view_invoice, name='view_invoice'),
    # website management
    path('sitemanagement/', sitemanagement, name='admin-sitemanagement'),
    # suppliers
    path('suppliers/', suppliers, name='admin-suppliers'),


    path('upload_files/<int:id>/', upload_files, name='upload_files'),
]

