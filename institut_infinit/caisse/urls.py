from django.urls import  path



from .views import *


urlpatterns = [
    # homepage
    path('caisse/', caisse, name='caisse'),

    # section carte cadeau
    path('check_giftcard_balance/', check_giftcard_balance, name='check_giftcard_balance'),
    path('generate_giftcode/', generate_giftcode, name='generate_giftcode'),

    # section utilisateurs
    path('search_customer/', search_customer, name='search_customer'),
    path('save_infos_customer/', save_infos_customer, name='save_infos_customer'),
    path('add_new_customer/', add_new_customer, name='add_new_customer'),
    path('set_anonymous_customer/', set_anonymous_customer, name='set_anonymous_customer'),

    # section services et produits
    path('filter_products/', filter_products, name='filter_products'),
    path('search_service/', search_service, name='search_service'),

    # facturation
    path('create_invoice/', create_invoice, name='create_invoice'),
    path('print_invoice/<int:invoice_id>/', print_invoice, name='print_invoice'),
    

    # login/logout
    path('caisse_login/', caisse_login, name='caisse_login'),
    path('caisse_logout/', caisse_logout, name='caisse_logout'),

]

    
    
   
   
    



   
