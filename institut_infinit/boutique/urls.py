from django.urls import path
from . import views

urlpatterns = [
    # Boutique
    path('', views.index, name="boutique-index"),
    path('produits/', views.products, name="produits"),
    path('produits/<str:productId>', views.productInfo, name="produit-info"),
    path('produits/<str:productId>/add_to_cart', views.add_to_cart, name="add_to_cart"),
    path('services/', views.services, name="services"),
    path('faq/', views.faq, name="faq"),
    path('apropos/', views.about, name="apropos"),
    path('problematiques/<str:probId>', views.treatments, name="panier"),
    path('politique/', views.politique, name='politique'),

    # Formulaire
    path('connexion/', views.custom_login, name="connexion"),
    path('inscription/', views.register, name="inscription"),
    path('resetMotDePasse/', views.ForgettenPassword, name="ResetMotDePasse"),
    path('resetpw/<str:uidb64>/<str:token>', views.resetpw, name='resetpw'),
    path('contact/', views.contact, name="contact"),

    # Utilisateur
    path('profil/', views.profil, name="profil"),
    path('modifierprofil/', views.editprofil, name="modifierprofil"),
    path('changepw/', views.changepw, name='changepw'),
    path('panier/', views.panier, name="panier"),
    path('confirmationcommande/', views.confirmation_commande, name="confirmcommande"),
    path('removeprodcart/<int:cartId>/', views.removeprodcart, name="removeprodcart"),
    path('addprodcart/<int:cartId>/', views.addprodcart, name="addprodcart"),
    path('reducprodcart/<int:cartId>/', views.reducprodcart, name="reducprodcart"),
    path('exportationclient/<int:id>/', views.exportation_client, name='exportation_client'),
    path('deleteaccount/', views.deleteaccount, name='deleteaccount'),
    path('finalizepayment/', views.finalizePayment, name='finalizepayment'),
    path('sendinvoice/<int:invoice_id>', views.sendinvoice, name='sendinvoice'),
    path('add_review/<str:productId>', views.add_review, name='add_review'),
    path('review_service/<str:servId>', views.review_service, name='review_service'),
    path('add_review_service/<str:servId>', views.add_review_service, name='add_review_service'),

    # Autre
    path('activate/<str:uidb64>/<str:token>', views.activate, name='activate'),
    path('confirmation/', views.confirmation, name="confirmationEnvoie"),
    path('logout/', views.custom_logout, name='logout'),
]
