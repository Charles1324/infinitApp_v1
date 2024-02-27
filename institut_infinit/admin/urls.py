from django.urls import path
from .views import *
from django.conf.urls.static import static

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
    path('category/edit/<int:category_id>/', edit_category, name='edit_category'),
    path('category/perm_remove/<int:category_id>/', permanent_remove_category, name='permanent_remove_category'),
    path('category/add/', edit_category, name='add_category'),
    path('category/toggle_category_visibility/<int:category_id>/', toggle_category_visibility, name='toggle_category_visibility'),
    # products
    path('products/', products, name='admin-products'),
    path('products/edit/<int:prod_id>/', edit_product, name='edit_product'),
    path('products/add/', edit_product, name='add_product'),
    path('products/perm_remove/<int:prod_id>/', permanent_remove_product, name='permanent_remove_product'),
    path('products/toggle_prod_visibility/<int:product_id>/', toggle_product_visibility, name='toggle_product_visibility'),
    path('products/toggle_prod_visibility_home/<int:product_id>/', toggle_product_visibility_home, name='toggle_product_visibility_home'),
    path('products/viewreviews/<int:fk_product>/', edit_prod_review, name='edit_prod_review'),
    path('products/toggle_prodreview_visibility/<int:review_id>/', toggle_prodreview_visibility, name='toggle_prodreview_visibility'),
    # giftcards
    path('giftcards/', giftcards, name='admin-giftcards'),
    path('giftcards/view/<int:giftcard_id>/', view_giftcard, name='view_giftcard'),
    # users
    path('users/', users, name='admin-users'),
    path('users/view/<int:id>/', view_user, name='view_user'),
    path('users/delete/<int:id>/', toggle_user_delete, name='toggle_user_delete'),
    path('users/active/<int:id>/', toggle_user_active, name='toggle_user_active'),
    path('users/add_credits/<int:id>/<int:credit_events>/', add_credits, name='add_credits'),
    # employes
    path('employees/', employees, name='admin-employee'),
    path('employees/view/<int:id>/', view_employee, name='view_employee'),
    path('employees/edit/<int:id>/', edit_employee, name='edit_employee'),
    path('employees/remove_employee/<int:id>/', remove_employee, name='remove_employee'),
    path('employees/add_employee/<int:id>/', add_employee, name='add_employee'),
    path('employees/remove_emp_picture/<str:path>/<int:id>', remove_emp_picture, name='remove_emp_picture'),
    path('employees/add_serviceemployee/<int:id>/<int:serv_id>/', add_serviceemployee, name='add_serviceemployee'),
    path('employees/remove_serviceemployee/<int:id>/<int:serv_id>/', remove_serviceemployee, name='remove_serviceemployee'),
    # invoices
    path('invoices/', invoices, name='admin-invoices'),
    path('invoices/view/<int:invoice_id>/', view_invoice, name='view_invoice'),
    path('invoices/perm_remove/<int:invoice_id>/', permanent_remove_invoice, name='permanent_remove_invoice'),
    path('invoices/print/<int:invoice_id>/', print_invoices, name='print_invoices'),
    path('invoices/viewprint/<int:invoice_id>/', view_print_invoice, name='view_print_invoice'),
    path('invoices/update/<int:invoice_id>/<str:sendmail>/', complete_invoice, name='complete_invoice'),
    path('invoices/cancel/<int:invoice_id>/', cancel_invoice, name='cancel_invoice'),
    # website management
    path('sitemanagement/', sitemanagement_home, name='admin-sitemanagementhome'),
    path('sitemanagement/homeimages/', view_sitemanagement_homeimages, name='view_sitemanagement_homeimages'),
    path('sitemanagement/homeimages/add/', edit_sitemanagement_homeimages, name='edit_sitemanagement_homeimages'),
    path('sitemanagement/perm_removehomeimg/<int:img_id>/', permanent_remove_homeimg, name='permanent_remove_homeimg'),
    path('sitemanagement/toggle_service_visibility_homepage/<int:serv_id>/', toggle_service_visibility_homepage, name='toggle_service_visibility_homepage'),
    path('sitemanagement/toggle_promotion_visibility_homepage/<int:promo_id>/', toggle_promotion_visibility_homepage, name='toggle_promotion_visibility_homepage'),
    # services
    path('services/add/', edit_service, name='add_service'),
    path('services/edit/<int:serv_id>/', edit_service, name='edit_service'),
    path('services/perm_remove/<int:serv_id>/', permanent_remove_service, name='permanent_remove_service'),
    path('services/permanent_remove_achievimg/<int:id>/', permanent_remove_achievimg, name='permanent_remove_achievimg'),
    path('services/add/achievements/<int:fk_service>/', add_service_achievements, name='add_service_achievements'),
    path('services/view/achievements/<int:fk_service>/', view_service_achievements, name='view_service_achievements'),
    path('services/toggle_serv_visibility/<int:serv_id>/', toggle_service_visibility, name='toggle_service_visibility'),
    path('services/viewreviews/<int:fk_service>/', edit_serv_review, name='edit_serv_review'),
    path('services/toggle_servreview_visibility/<int:review_id>/', toggle_servreview_visibility, name='toggle_servreview_visibility'),
    # suppliers
    path('suppliers/', suppliers, name='admin-suppliers'),
    path('suppliers/add/', edit_supplier, name='add_supplier'),
    path('suppliers/edit/<int:sup_id>/', edit_supplier, name='edit_supplier'),
    path('suppliers/perm_remove/<int:sup_id>/', permanent_remove_supplier, name='permanent_remove_supplier'),
    path('suppliers/perm_remove_with_products/<int:sup_id>/', permanent_remove_supplier_with_products, name='permanent_remove_supplier_with_products'),
    path('suppliers/toggle_supplier_visibility/<int:sup_id>/', toggle_supplier_visibility, name='toggle_supplier_visibility'),
    # promotions
    path('promotions/', promotions, name='admin-promotions'),
    path('promotions/edit/<int:promo_id>/', edit_promotion, name='edit_promotion'),
    path('promotions/perm_remove/<int:promo_id>/', permanent_remove_promo, name='permanent_remove_promo'),
    path('promotions/add/', edit_promotion, name='add_promotion'),
    # upload employee - peut etre a changer
    path('upload_files/<int:id>/', upload_files, name='upload_files'),
    # rapports
    path('reports/', reports, name='admin-reports'),
    path('reports/print/sale', print_salereports, name='print_salereports'),
    path('reports/print/cat', print_catreports, name='print_catreports'),
    path('reports/print/inventory', print_inventory, name='print_inventory'),
    # commandes en ligne
    path('onlineorders/', onlineorders, name='admin-onlineorders'),
    # faq
    path('faq/', faqs, name='admin-faqs'),
    path('faq/edit/<int:id>/', edit_faq, name='edit_faq'),
    path('faq/add/', edit_faq, name='add_faq'),
    path('faq/perm_remove/<int:id>/', permanent_remove_faq, name='permanent_remove_faq'),
    #traitements
    path('treatments/', treatments, name='admin-treatments'),
    path('treatments/edit/<int:treat_id>/', edit_treatment, name='edit_treatment'),
    path('treatmentsplans/edit/<int:fk_plan>/', edit_treatmentplan, name='edit_treatmentplan'),
    path('treatmentsplans/add/<int:fk_treatment>/', add_treatmentplan, name='add_treatmentplan'),
    path('treatmentsopt/add/<int:fk_plan>/', add_treatmentopt, name='add_treatmentopt'),
    path('treatments/add/', edit_treatment, name='add_treatment'),
    path('treatments/toggle_treatment_visibility/<int:treat_id>/', toggle_treatment_visibility, name='toggle_treatment_visibility'),
    path('treatments/permanent_remove_treatment/<int:treat_id>/', permanent_remove_treatment, name='permanent_remove_treatment'),
    path('treatments/permanent_remove_treatmentplan/<int:treatplan_id>/', permanent_remove_treatplan, name='permanent_remove_treatplan'),
    path('treatments/permanent_remove_treatopt/<int:treatopt_id>/', permanent_remove_treatopt, name='permanent_remove_treatopt'),
    #json
    path('getServices/', getServices, name='getServices'),
    path('getProducts/', getProducts, name='getProducts'),
    path('getProdReviews/<int:fk_product>/', getProdReviews, name='getProdReviews'),
    path('getCategories/', getCategories, name='getCategories'),
    path('getServReviews/<int:fk_service>/', getServReviews, name='getServReviews'),
    path('getTreatments/', getTreatments, name='getTreatments'),
    path('getTreatmentsPlans/<int:fk_treatment>/', getTreatmentsPlan, name='getTreatmentsPlan'),
    path('getTreatmentsOption/<int:fk_plan>/', getTreatmentsOption, name='getTreatmentsOption'),
    path('getHomeImg/', getHomeImg, name='getHomeImg'),
    path('getOnlineOrders/<str:area>/', getOnlineOrders, name='getOnlineOrders'),
    path('getAchievementsImg/<int:fk_service>/', getAchievementsImg, name='getAchievementsImg'),
    path('getSuppliers/', getSuppliers, name="getSuppliers"),
    path('getPromotionsImages/', getPromotionsImages, name="getPromotionsImages"),
    #Exportation de donnees pour le client -> courriel
    path('exportationclient/<int:id>/', exportation_client, name='exportation_client'),
]
# Serve media files during development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
