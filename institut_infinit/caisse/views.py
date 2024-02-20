import string
import random
from django.db.models import Sum
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from .forms import CaisseClientForms, CaisseServiceForms, GiftcardForm
from .models import *
from django.db import models
from django.utils import timezone


def add_giftcard(request):
    if request.method == 'POST':
        form = GiftcardForm(request.POST)
        if form.is_valid():
            gift_initial_value = form.cleaned_data['gift_initial_value']
            generate_giftcode(gift_initial_value)
            giftcard_code, giftcard_balance, creation_date = generate_giftcode(gift_initial_value)
            context = {'giftcard_code': giftcard_code, 'giftcard_balance': giftcard_balance,
                       'creation_date': creation_date}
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
        giftcard = Giftcards.objects.create(gift_code=giftcard_code, gift_initial_value=giftcard_balance,
                                            gift_creationdate=creation_date)
        giftcard.save()
    return giftcard_code, giftcard_balance, creation_date


def check_giftcard_balance(request):
    if request.method == "POST":
        code = request.POST.get('giftcard_code')
        try:
            giftcard = Giftcards.objects.get(gift_code=code)
            total_transactions = GiftcardsTransactions.objects.filter(fk_giftcard=giftcard.giftcard_id).aggregate(
                Sum('giftt_event'))
            total_event_sum = total_transactions.get('giftt_event__sum')

            if total_event_sum is None:
                balance = giftcard.gift_initial_value

            elif total_event_sum >= giftcard.gift_initial_value:
                 balance = 0

            else:
                balance = giftcard.gift_initial_value - total_event_sum
            
            return JsonResponse({'balance': balance})
        except Giftcards.DoesNotExist:
            return JsonResponse({'error': 'Carte cadeau non trouvée.'}, status=404)
    else:
        return JsonResponse({'error': 'Méthode non autorisée'}, status=405)


def giftcards(request):
    giftcard_code = generate_giftcode()
    return HttpResponse(giftcard_code)


def caisse(request):
    
    customer = CaisseClientForms()
    service = CaisseServiceForms()
    products = Products.objects.all()
    productscategories = ProductsCategories.objects.all()
    productssuppliers = Suppliers.objects.all()
    services = Services.objects.all()
    users = AuthUser.objects.all()
    infos = Infos.objects.first()
 

    

   

    return render(request, "caisse/caisse.html", {'customer': customer, 'service': service, 'products': products,
                                                  'productscategories': productscategories, 'services': services,
                                                  'productssuppliers': productssuppliers, 'users': users , 'infos': infos})


def search_customer(request):
    if 'term' in request.GET:
        qs = AuthUser.objects.filter(
            models.Q(first_name__icontains=request.GET['term']) |
            models.Q(last_name__icontains=request.GET['term']) |
            models.Q(email__icontains=request.GET['term']) |
            models.Q(phone__icontains=request.GET['term'])
        ).annotate(total_credits=Sum('credits__credit_event'))

     
        results = [{
            'label': f"{user.first_name} {user.last_name}  ({user.phone})",
            'first_name': user.first_name,
            'last_name': user.last_name,
            'email': user.email,
            'phone': user.phone,
            'total_credits': user.total_credits if user.total_credits else 0,
            'selected_customer_id': user.id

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


def filter_products(request):
    cat_select_value = request.GET.get('cat_select', None)
    vendor_select_value = request.GET.get('vendor_select', None)
    product_query = request.GET.get('product_search', None)
    sort_field = request.GET.get('sort_field', 'prod_name')
    sort_order = request.GET.get('sort_order', 'desc')

    products = Products.objects.all()

    if cat_select_value:
        products = products.filter(fk_category__category_id=cat_select_value)
    if vendor_select_value:
        products = products.filter(fk_company__sup_id=vendor_select_value)
    if product_query:
        products = products.filter(prod_name__icontains=product_query)

    if sort_field:
        products = products.order_by(sort_field)

    if sort_order == 'desc':
        sort_field = f"-{sort_field}"
        products = products.order_by(sort_field)

    products_data = list(
        products.values('prod_id', 'prod_name', 'fk_category__cat_name', 'fk_company__sup_companyname', 'prod_price',
                        'prod_stock'))

    return JsonResponse({'products': products_data})

def save_infos_customer(request):
    if request.method == 'POST':
        form = CaisseClientForms(request.POST)
        if form.is_valid():
            
            selected_customer_id = request.POST.get('selected_customer_id')
    
            
            
            user_instance = AuthUser.objects.get(pk=selected_customer_id)
            
            
            user_instance.first_name = form.cleaned_data['first_name']
            user_instance.last_name = form.cleaned_data['last_name']
            user_instance.email = form.cleaned_data['email']
            user_instance.phone = form.cleaned_data['phone']
            
            
            user_instance.save()
            
            
            return JsonResponse({'message': 'Les informations client ont été mises à jour avec succès.'})
        else:
            
            return JsonResponse({'errors': form.errors}, status=400)
    else:
        
        return JsonResponse({'error': 'La requête doit être de type POST.'}, status=405)
    


    

def add_new_customer(request):
    if request.method == 'POST':
  
        form = CaisseClientForms(request.POST)
        if form.is_valid():
            form.instance.username = form.cleaned_data['email']
            form.instance.is_superuser = 0
            form.instance.is_staff = 0
            form.instance.is_active = 1
            form.instance.date_joined = timezone.now()
            form.instance.rappelrdv = 0
            form.instance.lastminuteoffer = 0
            form.instance.newpromo = 0          

            form.save()
            
            return JsonResponse({'message': 'Le client a été ajouté avec succès.'})
        else:
                
            return JsonResponse({'errormsg': 'Erreur lors de l\'ajout du client.'}, status=400)

    
