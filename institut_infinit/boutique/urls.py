from django.urls import path
from . import views

urlpatterns = [
    # Boutique
    path('', views.index, name="boutique-index"),
    path('produits/', views.produits, name="produits"),
    path('produits/<str:productId>', views.produitInfo, name="produit-info"),
    path('produits/<str:productId>/add_to_cart', views.add_to_cart, name="add_to_cart"),
    path('services/', views.services, name="services"),
    path('faq/', views.faq, name="faq"),
    path('apropos/', views.apropos, name="apropos"),
    path('problematiques/<int:probId>', views.problematiques, name="panier"),
    path('politique/', views.politique, name='politique'),

    # Formulaire
    path('connexion/', views.custom_login, name="connexion"),
    path('inscription/', views.inscription, name="inscription"),
    path('resetMotDePasse/', views.ForgettenPassword, name="ResetMotDePasse"),
    path('resetpw/<str:uidb64>/<str:token>', views.resetpw, name='resetpw'),
    path('contact/', views.contact, name="contact"),

    # Utilisateur
    path('profil/', views.profil, name="profil"),
    path('modifierprofil/', views.modifierprofil, name="modifierprofil"),
    path('changepw/', views.changepw, name='changepw'),
    path('panier/', views.panier, name="panier"),
    path('confirmationcommande/', views.confirmation_commande, name="confirmcommande"),
    path('removeprodcart/<int:cartId>/', views.removeprodcart, name="removeprodcart"),
    path('addprodcart/<int:cartId>/', views.addprodcart, name="addprodcart"),
    path('reducprodcart/<int:cartId>/', views.reducprodcart, name="reducprodcart"),
    path('exportationclient/<int:id>/', views.exportation_client, name='exportation_client'),
    path('deleteaccount/', views.deleteaccount, name='deleteaccount'),
    path('finalizepayment/', views.finalizePayment, name='finalizepayment'),

    # Autre
    path('activate/<str:uidb64>/<str:token>', views.activate, name='activate'),
    path('confirmation/', views.confirmation, name="confirmationEnvoie"),
    path('logout/', views.custom_logout, name='logout'),
]
