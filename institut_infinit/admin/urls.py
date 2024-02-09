from django.urls import path
from .views import *
from django.conf.urls.static import static
from django.conf import settings


urlpatterns = [
    #homepage
    path('homepage/', homepage, name='admin-homepage'),
    # login/logout
    path('', custom_login, name='admin-login'),
    path('logout/', custom_logout, name='admin-logout'),
    # infos de la compagnie
    path('infos/', edit_infos, name='admin-infos'),
    # politique de confidentialite
    path('politique/', edit_politique, name='admin-politique'),
    # about us
    path('aboutus/', edit_aboutus, name='admin-aboutus'),
    # product category
    path('category/<int:category_id>/edit/', edit_category, name='edit_category'),
    path('category/<int:category_id>/perm_remove/', permanent_remove_category, name='permanent_remove_category'),
    path('category/add/', edit_category, name='add_category'),
    # products
    path('products/', products, name='admin-products'),
    path('products/<int:prod_id>/edit/', edit_product, name='edit_product'),
    path('products/add/', edit_product, name='add_product'),
    path('products/<int:prod_id>/perm_remove/', permanent_remove_product, name='permanent_remove_product'),
    path('products/toggle_prod_visibility/<int:product_id>/', toggle_product_visibility, name='toggle_product_visibility'),
    path('products/toggle_category_visibility/<int:category_id>/', toggle_category_visibility, name='toggle_category_visibility'),
    path('products/toggle_serv_visibility/<int:serv_id>/', toggle_service_visibility, name='toggle_service_visibility'),
    # giftcards
    path('giftcards/', giftcards, name='admin-giftcards'),
    path('giftcards/<int:giftcard_id>/view/', view_giftcard, name='view_giftcard'),
   

    # users
    path('users/', users, name='admin-users'),
    path('users/<int:id>/view/', view_user, name='view_user'),
    path('users/<int:id>/delete', toggle_user_delete, name='toggle_user_delete'),
    path('users/<int:id>/active', toggle_user_active, name='toggle_user_active'),
    # employes
    path('employees/', employees, name='admin-employee'),
    path('employees/<int:id>/view/', view_employee, name='view_employee'),
    path('employees/<int:id>/edit/', edit_employee, name='edit_employee'),
    path('employees/remove_employee/<int:id>/', remove_employee, name='remove_employee'),
    path('employees/add_employee/<int:id>/', add_employee, name='add_employee'),
    # invoices
    path('invoices/', invoices, name='admin-invoices'),
    path('invoices/<int:invoice_id>/view/', view_invoice, name='view_invoice'),
    path('invoices/<int:invoice_id>/perm_remove/', permanent_remove_invoice, name='permanent_remove_invoice'),
    path('invoices/<int:invoice_id>/print/', print_invoice, name='print_invoice'),
    path('invoices/<int:invoice_id>/update/', complete_invoice, name='complete_invoice'),
    # website management
    path('sitemanagement/', sitemanagement, name='admin-sitemanagement'),
    path('sitemanagement/homepage', sitemanagement_home, name='admin-sitemanagementhome'),
    path('sitemanagement/toggle_service_visibility_homepage/<int:serv_id>/', toggle_service_visibility_homepage, name='toggle_service_visibility_homepage'),
    path('sitemanagement/toggle_promotion_visibility_homepage/<int:promo_id>/', toggle_promotion_visibility_homepage, name='toggle_promotion_visibility_homepage'),
    # services
    path('services/add/', edit_service, name='add_service'),
    path('services/<int:serv_id>/edit/', edit_service, name='edit_service'),
    path('services/<int:serv_id>/perm_remove/', permanent_remove_service, name='permanent_remove_service'),
    # suppliers
    path('suppliers/', suppliers, name='admin-suppliers'),
    path('suppliers/add/', edit_supplier, name='add_supplier'),
    path('suppliers/<int:sup_id>/edit/', edit_supplier, name='edit_supplier'),
    path('suppliers/<int:sup_id>/perm_remove/', permanent_remove_supplier, name='permanent_remove_supplier'),
    path('suppliers/<int:sup_id>/perm_remove_with_products/', permanent_remove_supplier_with_products, name='permanent_remove_supplier_with_products'),
    # promotions
    path('promotions/', promotions, name='admin-promotions'),
    path('promotions/<int:promo_id>/edit/', edit_promotion, name='edit_promotion'),
    path('promotions/<int:promo_id>/perm_remove/', permanent_remove_promo, name='permanent_remove_promo'),
    path('promotions/add/', edit_promotion, name='add_promotion'),
    # upload employee - peut etre a changer
    path('upload_files/<int:id>/', upload_files, name='upload_files'),
    # rapports
    path('reports/', reports, name='admin-reports'),
    path('reports/print/sale', print_salereports, name='print_salereports'),
    path('reports/print/cat', print_catreports, name='print_catreports'),
    # commandes en ligne
    path('onlineorders/', onlineorders, name='admin-onlineorders'),
    # faq
    path('faq/', faqs, name='admin-faqs'),
    path('faq/<int:id>/edit/', edit_faq, name='edit_faq'),
    path('faq/add/', edit_faq, name='add_faq'),
    path('faq/<int:id>/perm_remove/', permanent_remove_faq, name='permanent_remove_faq'),
    #traitements
    path('treatments/', treatments, name='admin-treatments'),
    path('treatments/toggle_treatment_visibility/<int:treat_id>/', toggle_treatment_visibility, name='toggle_treatment_visibility'),
    
    #json
    path('getServices', getServices, name='getServices'),
    path('getPromotions', getPromotions, name='getPromotions'),
]
