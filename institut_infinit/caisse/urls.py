from django.urls import include, path

from .views import *


urlpatterns = [
    path('caisse/', caisse, name='caisse'),
    path('add_giftcard/', add_giftcard, name='add_giftcard'),
    path('search_customer/', search_customer, name='search_customer'),
    path('search_service/', search_service, name='search_service'),



   
]