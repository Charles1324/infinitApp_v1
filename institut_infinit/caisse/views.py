import string
import random
from django.db.models import Sum
from django.shortcuts import render
from django.http import HttpResponse , JsonResponse
from .forms import CaisseClientForms , CaisseServiceForms , GiftcardForm
from .models import *
from django.db import models
from django.views.decorators.http import require_http_methods
from django.utils import timezone




def add_giftcard(request):
    if request.method == 'POST':
        form = GiftcardForm(request.POST)
        if form.is_valid():
            gift_initial_value = form.cleaned_data['gift_initial_value']           
            generate_giftcode(gift_initial_value)     
            giftcard_code, giftcard_balance, creation_date = generate_giftcode(gift_initial_value)           
            context = {'giftcard_code': giftcard_code, 'giftcard_balance': giftcard_balance, 'creation_date': creation_date}
            return render(request, 'caisse/giftcard.html', context)
    else: 
        form = GiftcardForm()
    return render(request, 'caisse/add_giftcard.html', {'form': form})

def generate_giftcode(giftcard_balance):
    charset = string.ascii_uppercase + string.digits[1:]
    giftcard_code = ''.join(random.choice(charset) for _ in range(6))
    creation_date = timezone.now()  
    
    while Giftcards.objects.filter(gift_code=giftcard_code).exists():
        giftcard_code = ''.join(random.choice(charset) for _ in range(6))
        giftcard = Giftcards.objects.create(gift_code=giftcard_code, gift_initial_value=giftcard_balance, gift_creationdate=creation_date)
        giftcard.save()
    return giftcard_code, giftcard_balance, creation_date



def giftcards(request):
    giftcard_code = generate_giftcode()
    return HttpResponse(giftcard_code)

def caisse(request):
    customer = CaisseClientForms()
    service = CaisseServiceForms()
    products = Products.objects.all()
    productscategories = ProductsCategories.objects.all()
    services = Services.objects.all()
    
 
    return render(request, "caisse/caisse.html" , {'customer': customer, 'service': service, 'products': products, 'productscategories': productscategories, 'services': services})


   

def search_customer(request):
    if 'term' in request.GET:
        qs = AuthUser.objects.filter(
            models.Q(first_name__icontains=request.GET['term']) |
            models.Q(last_name__icontains=request.GET['term']) |
            models.Q(email__icontains=request.GET['term']) |
            models.Q(phone__icontains=request.GET['term'])
        ).annotate(total_credits=Sum('credits__credit_event'))
        results = [{
            'label': f"{user.first_name} {user.last_name}",
            'first_name': user.first_name,
            'last_name': user.last_name,
            'email': user.email,
            'phone': user.phone,
            'total_credits': user.total_credits if user.total_credits else 0,
        } for user in qs]
        
        return JsonResponse(results, safe=False)
    return JsonResponse([], safe=False)

def search_service(request):
    if 'term' in request.GET:
        qs = Services.objects.filter(
            models.Q(serv_name__icontains=request.GET['term']) 
          
        )
        results = [{
            'label': f"{service.serv_name}",
            'serv_name': service.serv_name,
            'serv_price': service.serv_price,
        } for service in qs]
        return JsonResponse(results, safe=False)
    return JsonResponse([], safe=False)
# Create your views here.

    