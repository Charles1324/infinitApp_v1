import string
import random
import json
import datetime
from django.db import transaction
from django.db.models import Sum
from django.shortcuts import render, redirect, get_object_or_404
from django.http import  JsonResponse
from .forms import CaisseClientForms, CaisseServiceForms
from django.views.decorators.http import require_http_methods
from django.views.decorators.csrf import csrf_exempt
from .models import *
from django.db import models
from django.utils import timezone
from django.contrib.auth import authenticate, login, logout
from django.contrib.admin.views.decorators import staff_member_required


# View DJANGO

#------------------------------------VIEWS Login/Logout------------------------------------#

# View pour la page de connexion de la caisse
# Si la méthode est POST, on vérifie les informations de connexion
def caisse_login(request):    
    error_message = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        # Si les informations de connexion sont correctes, on redirige l'utilisateur vers la page de la caisse
        if user is not None:
            login(request, user)
            return redirect('caisse') 
        # Sinon, on affiche un message d'erreur
        else:
            error_message = "Nom d'utilisateur ou mot de passe incorrect."
    return render(request, 'caisse/login.html', {'error_message': error_message})

# View pour la déconnexion de la caisse et redirection vers la page de connexion
def caisse_logout(request):
    logout(request)
    return redirect('caisse_login')

#------------------------------------END VIEWS Login/Logout------------------------------------#
#------------------------------------VIEWS Points & giftcards------------------------------------#


# View pour la création d'un code de carte cadeau
def generate_giftcode(giftcard_balance):
    # Génère un code de carte cadeau aléatoire de 6 caractères alphanumériques et vérifie s'il est unique
    charset = string.ascii_uppercase + string.digits[1:]
    giftcard_code = ''.join(random.choice(charset) for _ in range(6))
    creation_date = timezone.now()
    # Tant que le code généré existe déjà dans la base de données, on en génère un nouveau
    while Giftcards.objects.filter(gift_code=giftcard_code).exists():
        giftcard_code = ''.join(random.choice(charset) for _ in range(6))
    # Crée une nouvelle carte cadeau avec le code généré et le solde initial lorsqu'il est unique et on retourne les informations
    giftcard = Giftcards.objects.create(gift_code=giftcard_code, gift_initial_value=giftcard_balance,
                                            gift_creationdate=creation_date)
       
    return giftcard_code, giftcard_balance, creation_date


# View pour la vérification du solde d'une carte cadeau
@staff_member_required
def check_giftcard_balance(request):
    # Si la méthode est POST, on vérifie le solde de la carte cadeau
    if request.method == "POST":
        code = request.POST.get('giftcard_code')
        # On vérifie si la carte cadeau existe dans la base de données si oui, on calcule le solde restant et on le retourne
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
        # Si la carte cadeau n'existe pas, on retourne une erreur
        except Giftcards.DoesNotExist:
            return JsonResponse({'error': 'Carte cadeau non trouvée.'}, status=404)
    else:
        # Si la méthode n'est pas POST ou autre problème, on retourne une erreur 
        return JsonResponse({'error': 'Méthode non autorisée'}, status=405)

#------------------------------------END VIEWS Points & giftcards------------------------------------#

#------------------------------------VIEWS Caisse------------------------------------#
    
    # Views pour verrouiller la caisse
@staff_member_required
def lock_caisse(request):
    request.session['is_locked'] = True
    return JsonResponse({'status': 'locked'})

# Views pour déverrouiller la caisse
@staff_member_required
def unlock_caisse(request):
    request.session['is_locked'] = False
    return JsonResponse({'status': 'unlocked'})

# View générale pour la caisse
@staff_member_required
def caisse(request):
    # On vérifie si la caisse est verrouillée si oui, on redirige l'utilisateur vers la page de connexion sinon on affiche la page de la caisse
    is_locked = request.session.get('is_locked', False)
    
    #initialisation des formulaires et objets nécessaires pour la page de la caisse
    customer = CaisseClientForms()
    service = CaisseServiceForms()
    products = Products.objects.all()
    productscategories = ProductsCategories.objects.all()
    productssuppliers = Suppliers.objects.all()
    services = Services.objects.all()
    users = AuthUser.objects.all()
    infos = Infos.objects.first()

    #on retourne les données nécessaires pour la page de la caisse pour y avoir accès dans le template caisse.html
    return render(request, "caisse/caisse.html", {'customer': customer, 'service': service, 'products': products,
                                                  'productscategories': productscategories, 'services': services,
                                                  'productssuppliers': productssuppliers, 'users': users , 'infos': infos})


#------------------------------------END VIEWS Caisse------------------------------------#


#------------------------------------VIEWS Customer------------------------------------#

# View pour la recherche d'un client par nom, prénom, email ou téléphone
@staff_member_required
def search_customer(request):
    # Si la méthode est GET, on recherche un client par nom, prénom, email ou téléphone et on retourne les résultats trouvés en ajoutant le total des crédits du client
    if 'term' in request.GET:
        qs = AuthUser.objects.filter(
            models.Q(first_name__icontains=request.GET['term']) |
            models.Q(last_name__icontains=request.GET['term']) |
            models.Q(email__icontains=request.GET['term']) |
            models.Q(phone__icontains=request.GET['term'])
        ).annotate(total_credits=Sum('credits__credit_event'))

        # On retourne les résultats trouvés en format JSON pour chaque client trouvé par rapport à la recherche
        results = [{
            'label': f"{user.first_name} {user.last_name}  ({user.phone})",
            'first_name': user.first_name,
            'last_name': user.last_name,
            'email': user.email,
            'phone': user.phone,
            'total_credits': user.total_credits if user.total_credits else 0,
            'selected_customer_id': user.id

        } for user in qs]
        # Si aucun client n'est trouvé, on retourne un tableau vide sinon on retourne les résultats trouvés en format JSON
        return JsonResponse(results, safe=False)
    return JsonResponse([], safe=False)


# View servant a recuperer les informations d'un client inconnu (CAISSE) pour les afficher dans le formulaire de la caisse lorsque l'utilisateur cochera la case "Client anonyme"
@staff_member_required
def set_anonymous_customer(request):
    # On récupère les informations du client inconnu (CAISSE) et on les retourne en format JSON et on retourne les résultats trouvés en format JSON afin de les afficher dans le formulaire de la caisse
    CaisseUser = AuthUser.objects.get(username='CAISSE')
    data = {           
            'first_name': CaisseUser.first_name,
            'last_name': CaisseUser.last_name,
            'email': CaisseUser.email,
            'phone': CaisseUser.phone,
            'total_credits': 0,
            'selected_customer_id': CaisseUser.id
          }
    return JsonResponse(data, safe=False)

# View pour sauvegarder les informations d'un client dans la base de données lors de la modification par la caisse
@staff_member_required
def save_infos_customer(request):
    # Si la méthode est POST et que le formulaire est valide, on sauvegarde les informations du client dans la base de données 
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
            
            # On retourne un message de succès si les informations du client ont été mises à jour avec succès
            return JsonResponse({'message': 'Les informations client ont été mises à jour avec succès.'})
        else:
            # Sinon, on retourne un message d'erreur et un statut 400            
            return JsonResponse({'errors': form.errors}, status=400)
    else:
        # Si la méthode n'est pas POST, on retourne un message d'erreur et un statut 405
        return JsonResponse({'error': 'La requête doit être de type POST.'}, status=405)   


# View pour créer et  sauvegarder les informations d'un service dans la base de données lors de la création par la caisse    
@staff_member_required
def add_new_customer(request):
    # Si la méthode est POST et que le formulaire est valide, on sauvegarde les informations du client dans la base de données 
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
            
            # On retourne un message de succès si le client a été ajouté avec succès
            return JsonResponse({'message': 'Le client a été ajouté avec succès.'})
        else:
            # Sinon, on retourne un message d'erreur et un statut 400   
            return JsonResponse({'errormsg': 'Erreur lors de l\'ajout du client.'}, status=400)


#------------------------------------END VIEWS Customer------------------------------------#



#------------------------------------VIEWS Products & Services------------------------------------#
        
        
# View pour la recherche d'un service par nom ou prix
@staff_member_required
def search_service(request):
    # Si la méthode est GET, on recherche un service par nom ou prix et on retourne les résultats trouvés en format JSON pour chaque service trouvé par rapport à la recherche
    if 'term' in request.GET:
        qs = Services.objects.filter(
            models.Q(serv_name__icontains=request.GET['term'])

        )
        results = [{
            'label': f"{service.serv_name}",
            'serv_name': service.serv_name,
            'serv_price': service.serv_price,
        } for service in qs]
        # Si aucun service n'est trouvé, on retourne un tableau vide sinon on retourne les résultats trouvés en format JSON
        return JsonResponse(results, safe=False)
    return JsonResponse([], safe=False)

# View pour le filtrage des produits par catégorie, fournisseur et nom pour le tableau des produits
@staff_member_required
def filter_products(request):
    # on récupère les valeurs des filtres pour les produits
    cat_select_value = request.GET.get('cat_select', None)
    vendor_select_value = request.GET.get('vendor_select', None)
    product_query = request.GET.get('product_search', None)
    sort_field = request.GET.get('sort_field', 'prod_name')
    sort_order = request.GET.get('sort_order', 'desc')
    # on récupère les produits en fonction des filtres et on les retourne en format JSON 
    products = Products.objects.all()
 
    if cat_select_value:
        products = products.filter(fk_category__category_id=cat_select_value)
    if vendor_select_value:
        products = products.filter(fk_company__sup_id=vendor_select_value)
    if product_query:
        products = products.filter(prod_name__icontains=product_query)
    # on choisit le champ de tri et l'ordre de tri et on retourne les résultats 
    if sort_field:
        products = products.order_by(sort_field)

    if sort_order == 'desc':
        sort_field = f"-{sort_field}"
        products = products.order_by(sort_field)
    # si aucun produit n'est trouvé, on retourne un message d'erreur et un statut 404
    if not products.exists():
        return JsonResponse({'error': 'Aucun produit trouvé.'}, status=404)
    
    # on creer une liste de dictionnaires contenant les informations des differents produits trouvés et on les retourne en format JSON
    products_data = list( 
        products.values('prod_id', 'prod_name', 'fk_category__cat_name', 'fk_company__sup_companyname', 'prod_price',
                        'prod_stock', 'fk_category'))

    return JsonResponse({'products': products_data})


#------------------------------------END VIEWS Products & Services------------------------------------#
#------------------------------------VIEWS Invoice------------------------------------#

# View pour la création d'une facture et la sauvegarde des informations dans la base de données     
@csrf_exempt 
@require_http_methods(["POST"])
@transaction.atomic
@staff_member_required
def create_invoice(request):
    #on initialise les variables nécessaires pour la création de la facture en récupérant les données envoyées par la requête 
    try:
        giftcard_code = None
        giftcards_info = []
        data = json.loads(request.body)      
       
        #on extrait les données envoyées par la requête
        cart_total = data['cartTotal']
        subtotal = float(data['subtotal'])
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
        giftcardused = float(data['giftcardUsed'])
        pointsused = float(data['pointsUsed']) * -100
        pointsRatio = data['pointsRatio']
        pointEarned = int(subtotal * pointsRatio)
        giftcardCode = data['giftcardCode']      

        # Création de la facture 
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
        # pour chaque item dans le panier, on vérifie s'il s'agit d'un produit ou d'un service et on met à jour le stock du produit
        for product in cartItems:
            if product['type'] == "product":
                productSelect = Products.objects.get(prod_id=product['id'])
                productInstock = productSelect.prod_stock - product['quantity']
                Products.objects.filter(prod_id=product['id']).update(prod_stock=productInstock)
                
                #si le produit est une carte cadeau, on génère un code de carte cadeau et on l'ajoute à la facture et on fait une boucle pour générer le nombre de cartes cadeaux nécessaires
                if productSelect.fk_category_id == 9595:
                  
                  for i in range(product['quantity']):                   
                    giftcard_code, giftcard_balance, creation_date = generate_giftcode(productSelect.prod_price)
                    
                    #on ajoute les informations de la carte cadeau à la liste giftcards_info
                    giftcards_info.append({
                        "giftcard_code": giftcard_code,
                        "giftcard_balance": giftcard_balance,
                        "creation_date": creation_date
                    })

                #ensuite on ajoute les informations de la facture dans la table InvoiceDetails pour chaque produit de la transaction
                InvoiceDetails.objects.create(
                    fk_order=invoice,
                    fk_product=productSelect,
                    invdet_quantity=product['quantity'],
                    invdet_unitprice=product['price'],
                )
        
            #si le produit est un service, on ajoute les informations de la facture dans la table InvoiceDetails pour chaque service de la transaction  
            else:
                    serviceSelect = Services.objects.get(serv_id=product['id'])
                    InvoiceDetails.objects.create(
                        fk_order=invoice,
                        fk_service=serviceSelect,
                        invdet_quantity=product['quantity'],
                        invdet_unitprice=product['price'],
                        
                    )

       #on vérifie si une carte cadeau a été utilisée et on met à jour la table GiftcardsTransactions
        if giftcardused != 0:
            giftcard = Giftcards.objects.get(gift_code=giftcardCode)
            GiftcardsTransactions.objects.create(fk_giftcard=giftcard, giftt_event=giftcardused, fk_invoice=invoice)
           
        #si des points ont été utilisés, on met à jour la table Credits , si c'est le client anonyme (CAISSE) on met à jour la table Credits avec 0 points et sinon on met à jour la table Credits en ajoutant les points gagnés
        if pointsused != 0:
            Credits.objects.create(fk_user=user, credit_event=pointsused, fk_invoice=invoice)
        if user.username == 'CAISSE':
            Credits.objects.create(fk_user=user, credit_event=0, fk_invoice=invoice)
        else:
            Credits.objects.create(fk_user=user, credit_event=pointEarned, fk_invoice=invoice)
        
        #on retourne un message de succès si la facture a été créée avec succès ainsi que l'id de la facture et les informations des cartes cadeaux générées si elles existent
        data_to_return = {
            "success": True,
            "message": "Facture créée avec succès.",
            "invoice_id": invoice.invoice_id,           
        }

        if giftcards_info:
            data_to_return["giftcards"] = giftcards_info

        else:
            data_to_return["giftcards"] = []         
        
        return JsonResponse(data_to_return)
    #si une erreur survient lors de la création de la facture, on retourne un message d'erreur
    except Exception as e:
        return JsonResponse({"success": False, "message": str(e)})
    
    
# View afin de récupérer les informations de la BD dont on a besoin pour la création de la facture et les retourne 
@staff_member_required
def invoices(request):
    invoices = Invoices.objects.all()
    invoicedetails = InvoiceDetails.objects.all()
    authuser = AuthUser.objects.all()
    paymentmethod = PaymentMethod.objects.all()
    promotions = Promotions.objects.all()
    products = Products.objects.all()
    return render(request, "admin/invoices.html", {'invoices': invoices, 'invoicedetails' : invoicedetails, 'authuser' : authuser, 'paymentmethod' : paymentmethod, 'promotions' : promotions, 'products' : products})


# View pour afficher les détails d'une facture en fonction de son id dans un format imprimable
def print_invoice(request, invoice_id):
    #on récupère les informations de la facture en fonction de son id ainsi que les autres informations nécessaires pour l'affichage de la facture
    now = datetime.date.today()
    invoice = get_object_or_404(Invoices, invoice_id=invoice_id)
    infos = get_object_or_404(Infos, info_id=1)
    giftcardtrans = GiftcardsTransactions.objects.filter(fk_invoice=invoice_id)
    credits = Credits.objects.filter(fk_invoice=invoice_id, credit_event__gte=0)
    spentcredits = Credits.objects.filter(fk_invoice=invoice_id, credit_event__lte=0)
    related_products = InvoiceDetails.objects.filter(fk_order=invoice_id, fk_product__isnull=False)
    related_services = InvoiceDetails.objects.filter(fk_order=invoice_id, fk_service__isnull=False)
    subtotal = invoice.invoice_total - (invoice.invoice_tps + invoice.invoice_tvq)
    giftcardtransvalue = giftcardtrans.first()
    spentcreditsvalue = spentcredits.first()
  
    #si des points ou une/des cartes cadeaux ont été utilisés, on calcule le solde restant ainsi que le montant a payer
    if spentcredits.exists() and giftcardtrans.exists():
        spentcreditsindollar = spentcreditsvalue.credit_event / 100
        balancedue = (invoice.invoice_total + spentcreditsindollar) - giftcardtransvalue.giftt_event
    elif spentcredits.exists() and not giftcardtrans.exists():
        spentcreditsindollar = spentcreditsvalue.credit_event / 100
        balancedue = invoice.invoice_total + spentcreditsindollar
    elif giftcardtrans.exists() and not spentcredits.exists():
        spentcreditsindollar = 0
        balancedue = invoice.invoice_total - giftcardtransvalue.giftt_event
    else:
        spentcreditsindollar = 0
        balancedue = invoice.invoice_total

    #on propose à l'utilisateur de confirmer l'impression de la facture et ou lui affiche la boite de dialogue d'impression
    printconfirmation = True
    return render(request, "admin/printform/print_invoice.html",{'invoice': invoice,'related_products': related_products, 'related_services': related_services, 'infos': infos, 'now': now, 'credits': credits, 'subtotal': subtotal, 'printconfirmation': printconfirmation, 'spentcreditsindollar': spentcreditsindollar, 'giftcardtransvalue': giftcardtransvalue, 'balancedue': balancedue})



#------------------------------------END VIEWS Invoice------------------------------------#








