from django.shortcuts import render

def index(request):   
    return render(request, "boutique/index.html")

def produits(request):   
    return render(request, "boutique/produits.html")

def services(request):   
    return render(request, "boutique/services.html")