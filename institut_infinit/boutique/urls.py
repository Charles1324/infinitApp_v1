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
    path('connexion/', views.connexion, name="connexion"),
    path('inscription/', views.inscription, name="inscription"),
    path('profil/', views.profil, name="profil"),
    path('panier/', views.panier, name="panier"),
    path('problematiques/<str:prob_name>', views.problematiques, name="panier"),
]
