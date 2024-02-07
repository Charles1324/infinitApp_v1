from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="boutique-index"),
    path('produits/', views.produits, name="produits"),
    path('produits/<str:productId>', views.produitInfo, name="produit-info"),
    path('services/', views.services, name="services"),
    path('faq/', views.faq, name="faq"),
    path('apropos/', views.apropos, name="apropos"),
    path('contact/', views.contact, name="contact"),
    path('profil/', views.profil, name="profil"),
    path('panier/', views.panier, name="panier"),
    path('problematiques/<int:probId>', views.problematiques, name="panier"),
    path('inscription/', views.inscription, name="inscription"),
    path('activate/<str:uidb64>/<str:token>', views.activate, name='activate'),
    path('resetpw/<str:uidb64>/<str:token>', views.resetpw, name='resetpw'),
    path('connexion/', views.custom_login, name="connexion"),
    path('resetMotDePasse/', views.ForgettenPassword, name="ResetMotDePasse"),
    path('confirmation/', views.confirmation, name="confirmationEnvoie"),
    path('logout/', views.custom_logout, name='logout'),
    path('politique/', views.politique, name='politique'),
]
