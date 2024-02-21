from boutique.models import *

def treatments(request):
    treatments = Treatments.objects.filter(treat_visibility=1)
    return {"treatments": treatments}

def cart_products_count(request):
    cart_products_count = 0
    if request.user.is_authenticated:
        userId = request.user.pk
        cart_products_count = Cart.objects.filter(fk_user=userId).count()
    
    return {"cart_products_count" : cart_products_count}