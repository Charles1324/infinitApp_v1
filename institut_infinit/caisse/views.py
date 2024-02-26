import string
import random
import json
import datetime
from django.db import transaction
from django.db.models import Sum
from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, JsonResponse
from .forms import CaisseClientForms, CaisseServiceForms, GiftcardForm
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from .models import *
from django.db import models
from django.utils import timezone
from django.contrib.auth.decorators import user_passes_test
from django.contrib.auth import authenticate, login, logout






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

    if not products.exists():
        return JsonResponse({'error': 'Aucun produit trouvé.'}, status=404)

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
        
@csrf_exempt 
@require_http_methods(["POST"])
@transaction.atomic

def create_invoice(request):
   
    
    try:
        # Parse les données JSON reçues
        data = json.loads(request.body)
        
        
        # Extrait les données nécessaires
        cart_total = data['cartTotal']
        subtotal = data['subtotal']
        subtotal = float(subtotal) 
        user_id = data['userID']
        user = AuthUser.objects.get(id=user_id)
        tps = data['tps']
        tvq = data['tvq']
        total_discount = data['totalDiscount']
        location = data['location']
        payment_method = data['paymentMethod']
        paymentmethodID = PaymentMethod.objects.get(paymet_id=payment_method)
        cartItems = data['cartItems']
        status = data['status']
        giftcardused = data['giftcardUsed']
        giftcardused = float(giftcardused)
        pointsused = data['pointsUsed']
        pointsused = float(pointsused)
        pointsused = int(pointsused) * -100
        pointsRatio = data['pointsRatio']
        pointEarned = subtotal * pointsRatio
        pointEarned = int(pointEarned)
        
        giftcardCode = data['giftcardCode']


        
       
        
        
       
        invoice = Invoices.objects.create(
            fk_user=user,
            invoice_total=cart_total,
            invoice_tps=tps,
            invoice_tvq=tvq,
            invoice_discount=total_discount,
            invoice_location=location,
            fk_paymentmethod=paymentmethodID,           
            invoice_date=timezone.now(),
            invoice_status=status

        )
         
        for product in cartItems:
             
             if product['type'] == "product":
                 
                 productSelect = Products.objects.get(prod_id=product['id'])
                 productInstock = productSelect.prod_stock - product['quantity']
                 Products.objects.filter(prod_id=product['id']).update(prod_stock=productInstock)
                 
                 if productSelect.fk_category_id == 9595:
                     generate_giftcode(productSelect.prod_price)
                     giftcard_code, giftcard_balance, creation_date = generate_giftcode(productSelect.prod_price)
                     Giftcards.objects.create(gift_code=giftcard_code, gift_initial_value=productSelect.prod_price, gift_creationdate=creation_date)


                 
                     
                     

                 InvoiceDetails.objects.create(
                     
                    fk_order=invoice,
                    fk_product=productSelect,
                    invdet_quantity=product['quantity'],
                    invdet_unitprice=product['price'],
                    
                )
           
             elif product['type'] == "service":
                 serviceSelect = Services.objects.get(serv_id=product['id'])
                 InvoiceDetails.objects.create(
                    fk_order=invoice,
                    fk_service=serviceSelect,
                    invdet_quantity=product['quantity'],
                    invdet_unitprice=product['price'],
                )
        if serviceSelect.serv_name == "custom":
                    serviceSelect.serv_name = product['name']
                    serviceSelect.serv_price = product['price']
                    serviceSelect.save()
          
                
                
                    
                

            
        
        if giftcardused != 0:                   
            giftcard = Giftcards.objects.get(gift_code=giftcardCode)
            giftcardID = giftcard.giftcard_id
            giftcard_event = giftcardused
            GiftcardsTransactions.objects.create(fk_giftcard=giftcard, giftt_event=giftcard_event, fk_invoice=invoice)
            giftcardused = 0       
        if pointsused != 0:
            Credits.objects.create(fk_user=user, credit_event=pointsused, fk_invoice=invoice)  
            pointsused = 0
        Credits.objects.create(fk_user=user, credit_event=pointEarned, fk_invoice=invoice)
        return JsonResponse({"success": True, "message": "Facture Crée avec succès.", "invoice_id": invoice.invoice_id})
    
    except Exception as e:
        return JsonResponse({"success": False, "message": str(e)})
def invoices(request):
    invoices = Invoices.objects.all()
    invoicedetails = InvoiceDetails.objects.all()
    authuser = AuthUser.objects.all()
    paymentmethod = PaymentMethod.objects.all()
    promotions = Promotions.objects.all()
    products = Products.objects.all()
    return render(request, "admin/invoices.html", {'invoices': invoices, 'invoicedetails' : invoicedetails, 'authuser' : authuser, 'paymentmethod' : paymentmethod, 'promotions' : promotions, 'products' : products})

def print_invoice(request, invoice_id):
    now = datetime.date.today()
    invoice = get_object_or_404(Invoices, invoice_id=invoice_id)
    infos = get_object_or_404(Infos, info_id=1)
    credits = get_object_or_404(Credits, fk_invoice=invoice_id, credit_event__gte=0)
    related_products = InvoiceDetails.objects.filter(fk_order=invoice_id, fk_product__isnull=False)
    related_services = InvoiceDetails.objects.filter(fk_order=invoice_id, fk_service__isnull=False)   
    sum_credit_events = Credits.objects.filter(fk_user=invoice.fk_user).aggregate(Sum('credit_event'))
    subtotal = invoice.invoice_total - (invoice.invoice_tps + invoice.invoice_tvq)
    printconfirmation = True
    return render(request, "admin/printform/print_invoice.html",{'invoice': invoice,'related_products': related_products, 'related_services': related_services, 'infos': infos, 'sum_credit_events': sum_credit_events, 'now': now, 'credits': credits, 'subtotal': subtotal, 'printconfirmation': printconfirmation})

    
def view_invoice(request, invoice_id):
    invoice = get_object_or_404(Invoices, invoice_id=invoice_id)
    invoicedet = InvoiceDetails.objects.filter(fk_order=invoice.invoice_id)
    promotions = Promotions.objects.all()
    related_products = InvoiceDetails.objects.filter(fk_order=invoice_id, fk_product__isnull=False)
    related_services = InvoiceDetails.objects.filter(fk_order=invoice_id, fk_service__isnull=False)
    return render(request, "admin/view_invoice.html",{'invoice': invoice,'related_products': related_products, 'related_services': related_services, 'invoicedet': invoicedet, 'promotions': promotions}) 
