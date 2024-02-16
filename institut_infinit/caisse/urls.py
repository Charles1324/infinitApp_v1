from django.urls import include, path

from .views import *


urlpatterns = [
    path('caisse/', caisse, name='caisse'),
    path('add_giftcard/', add_giftcard, name='add_giftcard'),
    path('check_giftcard_balance/', check_giftcard_balance, name='check_giftcard_balance'),
    path('search_customer/', search_customer, name='search_customer'),
    path('search_service/', search_service, name='search_service'),
    path('filter_products/', filter_products, name='filter_products'),
    path('save_infos_customer/', save_infos_customer, name='save_infos_customer'),
    path('add_new_customer/', add_new_customer, name='add_new_customer'),
   
   
    



   
]