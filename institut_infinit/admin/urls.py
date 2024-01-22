from django.urls import path
from .views import custom_login, custom_logout, edit_infos, sitemanagement, products

urlpatterns = [
    path('', custom_login, name='admin-login'),
    path('logout/', custom_logout, name='admin-logout'), 
    path('infos/', edit_infos, name='admin-infos'),
    path('products/', products, name='admin-products'),
    path('sitemanagement/', sitemanagement, name='admin-sitemanagement'),
]
