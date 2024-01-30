from django.contrib.auth.decorators import login_required
from django.shortcuts import render
from .models import *


def index(request):
    treatments = Treatments.objects.all()
    
    data = {"treatments" : treatments}
    return render(request, "boutique/index.html", data)

def produits(request):
    treatments = Treatments.objects.all()
    products = Products.objects.all()
    
    data = {"products" : products, "treatments" : treatments}
    return render(request, "boutique/produits.html", data)

def produitInfo(request, productId):
    treatments = Treatments.objects.all()
    product = Products.objects.get(prod_id=productId)

    inStock = ""
    if product.prod_stock == 0:
        inStock = "disabled"

    return render(request, "boutique/produit-info.html", {"product" : product, "inStock" : inStock, "treatments" : treatments})

def services(request):
    treatments = Treatments.objects.all()
    services = Services.objects.all()
    feedbacks = ServicesReviews.objects.all()
    nbPage = len(ServicesReviews.objects.all()) / 3

    data = {"services" : services, "feedbacks" : feedbacks, "nbPage" : nbPage, "treatments" : treatments}
    return render(request, "boutique/services.html", data)

def faq(request):
    treatments = Treatments.objects.all()

    data = {"treatments" : treatments}
    return render(request, "boutique/faq.html", data)

def apropos(request):
    treatments = Treatments.objects.all()

    data = {"treatments" : treatments}
    return render(request, "boutique/apropos.html", data)

def contact(request):
    treatments = Treatments.objects.all()

    data = {"treatments" : treatments}
    return render(request, "boutique/contact.html", data)

def connexion(request):
    treatments = Treatments.objects.all()

    data = {"treatments" : treatments}
    return render(request, "boutique/connexion.html", data)

def inscription(request):
    treatments = Treatments.objects.all()

    data = {"treatments" : treatments}
    return render(request, "boutique/inscription.html", data)

@login_required
def profil(request):
    treatments = Treatments.objects.all()

    data = {"treatments" : treatments}
    return render(request, "boutique/profil.html", data)

@login_required
def panier(request):
    treatments = Treatments.objects.all()

    data = {"treatments" : treatments}
    return render(request, "boutique/panier.html", data)

def problematiques(request, probId):
    treatments = Treatments.objects.all()
    selectedTreatment = Treatments.objects.get(treat_id=probId)
    treatmentsPlans = TreatmentsPlans.objects.all()
    treatmentsOptions = TreatmentsOptions.objects.all()

    probName = selectedTreatment.treat_name.split()
    letters = ["e", "a", "o", "u", "h", "i"]

    if probName[-1][0].lower() in letters:
        probName = "d'" + probName[-1].capitalize()
    else:
        probName = "de " + probName[-1].capitalize()

    data = {
        "treatments" : treatments,
        "selectedTreatment" : selectedTreatment,
        "treatmentsPlans" : treatmentsPlans,
        "treatmentsOptions" : treatmentsOptions,
        "probName" : probName
        }
    return render(request, "boutique/problematiques.html", data)