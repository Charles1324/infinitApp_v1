from django.contrib.auth.decorators import login_required
from django.shortcuts import render

def index(request):
    return render(request, "boutique/index.html")

def produits(request):
    return render(request, "boutique/produits.html")

def produitInfo(request, productId):
    return render(request, "boutique/produit-info.html")

def services(request):
    return render(request, "boutique/services.html")

def faq(request):
    return render(request, "boutique/faq.html")

def apropos(request):
    return render(request, "boutique/apropos.html")

def contact(request):
    return render(request, "boutique/contact.html")

def connexion(request):
    return render(request, "boutique/connexion.html")

def inscription(request):
    return render(request, "boutique/inscription.html")

@login_required
def profil(request):
    return render(request, "boutique/profil.html")

@login_required
def panier(request):
    return render(request, "boutique/panier.html")

def problematiques(request, prob_name):
    return render(request, "boutique/problematiques.html")