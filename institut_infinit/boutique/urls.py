from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="boutique-index"),
    path('produits/', views.produits, name="produits"),
    path('services/', views.services, name="services"),
]
