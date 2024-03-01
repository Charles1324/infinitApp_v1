import random
import string
from django.contrib.auth.decorators import login_required
from django.shortcuts import get_object_or_404, render, redirect
from django.urls import reverse

from .models import *
from .forms import *

from django.conf import settings
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.mail import send_mail
from django.contrib.sites.shortcuts import get_current_site
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from django.utils.encoding import force_bytes, force_str
from django.contrib.auth import authenticate, login, logout
from .tokens import generate_token
from django.db.models import Sum
from django.utils.html import strip_tags
from django.core.mail import EmailMultiAlternatives

from datetime import datetime, timezone

def index(request):
    infos = get_object_or_404(Infos, info_id=1)
    imgHome = InfosImgAcceuil.objects.all()
    servicesOnHome = Services.objects.filter(serv_homepage=1)
    productsOnHome = Products.objects.filter(prod_homepage=1)
    promotions = Promotions.objects.all()
    currentDay = datetime.now()

    allProducts = []

    for product in productsOnHome:
        isPromo = False

        for promo in promotions:
            if currentDay.date() < promo.promo_dateend and currentDay.date() >= promo.promo_datestart and (product.fk_category == promo.fk_category or product.fk_company == promo.fk_company):
                isPromo = True
                break

        if isPromo:
            promoDiscount = promo.promo_discount / 100
            priceDiscount = product.prod_price * promoDiscount
            newPrice = product.prod_price - priceDiscount

            allProducts.append({"product" : product, "newPrice" : newPrice , "isPromo" : True})
        else:
            allProducts.append({"product" : product, "newPrice" : 0.0 , "isPromo" : False})

    promoIsActive = []

    for promo in promotions:
        if currentDay.date() < promo.promo_dateend and currentDay.date() >= promo.promo_datestart and promo.promo_picture != "":
            promoIsActive.append(promo)

    for img in imgHome:
        print(img.img_path)

    data = {"servicesOnHome" : servicesOnHome, "productsOnHome" : allProducts, "promotions" : promoIsActive, "infos" : infos, "imgAccueil" : imgHome}
    return render(request, "boutique/index.html", data)

def products(request):
    products = Products.objects.all()
    promotions = Promotions.objects.all()
    currentDay = datetime.now()

    allProducts = []

    for product in products:
        isPromo = False

        for promo in promotions:
            if currentDay.date() < promo.promo_dateend and currentDay.date() >= promo.promo_datestart and (product.fk_category == promo.fk_category or product.fk_company == promo.fk_company):
                isPromo = True
                break

        if isPromo:
            promoDiscount = promo.promo_discount / 100
            priceDiscount = product.prod_price * promoDiscount
            newPrice = product.prod_price - priceDiscount

            allProducts.append({"product" : product, "newPrice" : newPrice , "isPromo" : True})
        else:
            allProducts.append({"product" : product, "newPrice" : 0.0 , "isPromo" : False})

    suppliers = Suppliers.objects.all()
    categorys = ProductsCategories.objects.all()

    data = {"allProducts" : allProducts, "suppliers" : suppliers, "categorys" : categorys}
    return render(request, "boutique/produits.html", data)

def productInfo(request, productId):
    product = get_object_or_404(Products, prod_id=productId)
    promotions = Promotions.objects.all()
    currentDay = datetime.now()
    reviews = ProductsReviews.objects.filter(fk_product=productId)

    isPromo = False
    newPrice = 0

    for promo in promotions:
        if currentDay.date() < promo.promo_dateend and currentDay.date() >= promo.promo_datestart and (product.fk_category == promo.fk_category or product.fk_company == promo.fk_company):

            promoDiscount = promo.promo_discount / 100
            priceDiscount = product.prod_price * promoDiscount
            newPrice = product.prod_price - priceDiscount

            isPromo = True

    userIsLogin = request.user.is_authenticated

    inStock = ""
    if product.prod_stock == 0:
        inStock = "disabled"

    reviewsRating = []

    for review in reviews:
        ratingFill = []
        count = 0
        while count < 5:
            if count < review.review_rating:
                ratingFill.append("-fill")
            else:
                ratingFill.append("")
            count += 1
        
        reviewsRating.append({"review" : review, "rating" : ratingFill})

    return render(request, "boutique/produit-info.html", {
        "product" : product,
        "newPrice" : newPrice,
        "isPromo" : isPromo,
        "inStock" : inStock,
        "reviewsRating" : reviewsRating,
        "userIsLogin" : userIsLogin
        })

def services(request):
    services = Services.objects.all()
    feedbacks = ServicesReviews.objects.filter(review_visible=1)
    nbPage = len(ServicesReviews.objects.filter(review_visible=1)) / 3

    feedbacksRating = []

    for feedback in feedbacks:
        
        ratingFill = []
        count = 0
        while count < 5:
            if count < feedback.review_rating:
                ratingFill.append("-fill")
            else:
                ratingFill.append("")
            count += 1
        
        feedbacksRating.append({"feedback" : feedback, "rating" : ratingFill})

    data = {"services" : services, "feedbacksRating" : feedbacksRating, "nbPage" : nbPage}
    return render(request, "boutique/services.html", data)

def faq(request):
    faqs = Faq.objects.all()

    data = {"faqs" : faqs}
    return render(request, "boutique/faq.html", data)

def about(request):
    infos = Infos.objects.get()
    nbPage = len(AuthUser.objects.filter(is_staff=1)) / 4

    random_image = InfosImgAcceuil.objects.order_by('?').first() 
    random_image_path = random_image.img_path

    # Organisation des employé et des services pour la section employé
    employees = AuthUser.objects.filter(is_staff=1)
    sectionEmployees = []
    for employee in employees:
        servicesEmp = ServicesByEmp.objects.filter(fk_user=employee.id)
        if servicesEmp:
            sectionEmployees.append({"employee" : employee, "servicesEmp" : servicesEmp})

    # Organisation des images et des services pour les Achivements
    services = Services.objects.all()
    sectionAchivements = []
    for service in services:
        imagesAchivements = Achievements.objects.filter(fk_service=service.serv_id)
        if imagesAchivements:
            sectionAchivements.append({"service" : service, "images" : imagesAchivements})

    data = {
        "sectionEmployees" : sectionEmployees, 
        "nbPage" : nbPage, 
        "sectionAchivements" : sectionAchivements, 
        "infos" : infos,
        "random_image_path": random_image_path 
    }
    return render(request, "boutique/apropos.html", data)

def contact(request):

    if request.method == "POST":
        contactEmail = request.POST["email"]
        contactSubject = request.POST["subjet"]
        contactMessage = request.POST["message"]

        subject = f"CONTACT! - {contactSubject}"
        message = f"Courriel : {contactEmail}\n\nSujet : {contactSubject}\nMessage : {contactMessage}"
        from_email = settings.EMAIL_HOST_USER
        to_list = [settings.EMAIL_HOST_USER]
        send_mail(subject, message, from_email, to_list, fail_silently=True)

        subject = contactSubject
        message = "Votre message a bien été envoyer.\nNous vous répondrons aux courant des prochains jour ouvrable.\n\nMerci de votre patience.\n\nInstitut Infini-T"
        from_email = settings.EMAIL_HOST_USER
        to_list = [contactEmail]
        send_mail(subject, message, from_email, to_list, fail_silently=True)

        messages.success(request, "Votre message a été envoyer avec succès!")

    return render(request, "boutique/contact.html")

def register(request):

    if request.method == "POST":
        username = request.POST["email"]
        fname = request.POST["fname"]
        lname = request.POST["lname"]
        email = request.POST["email"]
        pass1 = request.POST["pass1"]
        pass2 = request.POST["pass2"]
        
        if User.objects.filter(email=email).exists():
            messages.error(request, "Le courriel saisi est déjà utiliser!")
            return redirect('inscription')
                            
        if pass1 != pass2:
            messages.error(request, "Le mot de passe saisi ne correspond pas!")
            return redirect('inscription')
        # elif len(pass1) < 10:
        #     messages.error(request, "Le mot de passe saisi est trop cours")
        #     return redirect('inscription')
        
        
        if fname.strip() == "" or lname.strip() == "" or email.strip() == "":
            messages.error(request, "Veuillez remplire tout les champs pour terminer l'inscription!")
            return redirect('inscription')
    
        myuser = User.objects.create_user(username, email, pass1)
        myuser.first_name = fname
        myuser.last_name = lname
        myuser.phone = None
        myuser.is_active = False
        myuser.save()

        subject = "Bienvenue sur la boutique en ligne d'Institut Infini-T!"
        message = f"Bonjour {myuser.first_name}!\n\nMerci de vous avoir inscrit sur notre site."
        from_email = settings.EMAIL_HOST_USER
        to_list = [myuser.email]
        send_mail(subject, message, from_email, to_list, fail_silently=True)

        token = generate_token.make_token(myuser)

        print(token)

        current_site = get_current_site(request)
        email_subject = "Confirmation de votre courriel - Institut Infini-T"
        message2 = render_to_string("email_confirmation.html", {
            "name" : myuser.first_name,
            "domain" : current_site.domain,
            "uid" : urlsafe_base64_encode(force_bytes(myuser.pk)),
            "token" : token
        })

        send_mail(email_subject, message2, from_email, to_list, fail_silently=True)
        messages.success(request, "Votre compte a été créer avec succès.\nVeuillez vérifier vos courriel pour confirmer l'activation.")
        return redirect("connexion")
    
    return render(request, "registration/inscription.html")

def activate(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        myuser = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist) as e:
        myuser = None
    
    if myuser is not None and generate_token.check_token(myuser, token):
        myuser.is_active = True
        myuser.save()

        messages.success(request, "Votre compte a été activé avec succès!")
        return redirect("connexion")
    elif myuser.is_active == 1:
        messages.success(request, "Votre compte a été activé avec succès!")
        return redirect("connexion")
    else:
        return render(request, "activation_failed.html")

def ForgettenPassword(request):
    if request.method == "POST":
        username = request.POST["username"]
        
        if User.objects.filter(username=username).exists():
    
            myuser = User.objects.get(username=username)

            if myuser.is_active != 0:
                from_email = settings.EMAIL_HOST_USER
                to_list = [myuser.email]

                current_site = get_current_site(request)
                email_subject = "Réinitialisation de mot de passe - Institut Infini-T"
                message2 = render_to_string("email_resetpassword.html", {
                    "domain" : current_site.domain,
                    "uid" : urlsafe_base64_encode(force_bytes(myuser.pk)),
                    "token" : generate_token.make_token(myuser)
                })
                send_mail(email_subject, message2, from_email, to_list, fail_silently=True)

            return redirect("confirmationEnvoie")
        else:
            return redirect("confirmationEnvoie")
    
    return render(request, "registration/resetpassword.html")

def resetpw(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        myuser = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist) as e:
        myuser = None

    if myuser is None:
        return render(request, "activation_failed.html")

    if request.method == "POST":
        pass1 = request.POST["password"]
        pass2 = request.POST["password2"]

        if pass1 != pass2:
            messages.error(request, "Le mot de passe saisi ne correspond pas!")
            return redirect('resetpw', uidb64, token)
        elif len(pass1) < 10:
            messages.error(request, "Le mot de passe saisi est trop cours")
            return redirect('changepw')
        
        if myuser is not None and generate_token.check_token(myuser, token):
            myuser.set_password(pass1)
            myuser.save()
            messages.success(request, "Le mot de passe a été réinitialiser avec succès!")
            return redirect("connexion")
        else:
            return render(request, "activation_failed.html")
    else:
        username = myuser.username
        return render(request, "registration/resetpw.html", {"username" : username})

def confirmation (request):
    return render(request, 'registration/confirmation.html')

def custom_login(request):
    error_message = None

    if request.method == 'POST':
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            return redirect('profil')
        else:
            messages.error(request, "Nom d'utilisateur ou mot de passe invalide")

    return render(request, 'registration/connexion.html', {'error_message': error_message})

def custom_logout(request):
    logout(request)
    return redirect('boutique-index')

def treatments(request, probId):
    treatments = Treatments.objects.all()
    selectedTreatment = get_object_or_404(Treatments, treat_id=probId)
    treatmentsPlans = TreatmentsPlans.objects.all()
    treatmentsOptions = TreatmentsOptions.objects.all()

    treatName = selectedTreatment.treat_name.split()
    letters = ["e", "a", "o", "u", "h", "i"]

    if treatName[-1][0].lower() in letters:
        treatName = "d'" + treatName[-1].capitalize()
    else:
        treatName = "de " + treatName[-1].capitalize()

    data = {
        "treatments" : treatments,
        "selectedTreatment" : selectedTreatment,
        "treatmentsPlans" : treatmentsPlans,
        "treatmentsOptions" : treatmentsOptions,
        "probName" : treatName
        }
    return render(request, "boutique/problematiques.html", data)

def politique(request):
    infos = Infos.objects.get()
    politique = infos.info_politique
    return render(request, "boutique/politique.html", {"politique" : politique})


@login_required
def exportation_client(request, id):
    infos = get_object_or_404(Infos, info_id=1)
    client_info = get_object_or_404(AuthUser, id=id)
    invoices = Invoices.objects.filter(fk_user=id)
    subject = "Voici les détails que vous avez demandés ( CONFIDENTIEL )"
    from_email = settings.EMAIL_HOST_USER
    to_email = [client_info.email]
 
    html_content = render_to_string('export_my_info.html', {
        'client_info': client_info,
        'invoices': invoices,
        'infos': infos,
    })
 
    email = EmailMultiAlternatives(subject, strip_tags(html_content), from_email, to_email)
    email.attach_alternative(html_content, "text/html")
 
    # Send the email
    email.send(fail_silently=True)
    messages.success(request, "Un courriel a été envoyer avec tout vos informations.")
    return redirect("profil") #retourne rien!!! <3 -- A verifier ici on pourrait renvoyer une confirmation dans sur la page pour afficher que le email a bien ete envoyer

@login_required
def profil(request):
    userId = request.user.pk
    myuser = AuthUser.objects.get(id=userId)
    sum_credit_events = Credits.objects.filter(fk_user=userId).aggregate(Sum('credit_event'))
    factures = Invoices.objects.filter(fk_user=userId)

    if request.method == "POST":

        if "actifalert" in request.POST:
            actifAlert = request.POST["actifalert"]

            if actifAlert == "activateAlert":
                if myuser.lastminuteoffer == 1:
                    messages.success(request, "Alerte a été désactivé.")
                    myuser.lastminuteoffer = False
                else:
                    messages.success(request, "L'alerte a été activé avec succès.")
                    myuser.lastminuteoffer = True
                myuser.save()

        if "promoalert" in request.POST:
            promoAlert = request.POST["promoalert"]

            if promoAlert == "promotionAlert":
                if myuser.newpromo == 1:
                    messages.success(request, "Les alertes de promotion ont été désactivé.")
                    myuser.newpromo = False
                else:
                    messages.success(request, "Les alertes de promotion ont été activé avec succès.")
                    myuser.newpromo = True
                myuser.save()

        return redirect("profil")

    allFacture = []

    for facture in factures:
        facturesDetails = InvoiceDetails.objects.filter(fk_order=facture.invoice_id)
        for factureDetail in facturesDetails:
            isService = False
            servId = ""
            if factureDetail.fk_service != None:
                isService = True
                servId = factureDetail.fk_service.serv_id
                break

        allFacture.append({"facture" : facture, "isService" : isService, "servId" : servId})


    data = {"user" : myuser, "sum_credit" : sum_credit_events, "allFactures" : allFacture}
    return render(request, "boutique/profil.html", data)

@login_required
def editprofil(request):
    user = request.user
    myuser = AuthUser.objects.get(id=user.pk)

    if request.method == "POST":
        fname = request.POST["fname"]
        lname = request.POST["lname"]
        email = request.POST["email"]
        phone = request.POST["phone"]
        address = request.POST["address"]
        city = request.POST["city"]
        postalCode = request.POST["postalCode"]
        region = request.POST["region"]
        country = request.POST["country"]

        if fname.strip() == "" or lname.strip() == "" or email.strip() == "":
            fname = myuser.first_name
            lname = myuser.last_name
            email = myuser.email

        if User.objects.filter(email=email).exists() and email != myuser.email:
            messages.error(request, "Le courriel saisi est déjà utiliser!")
            return redirect('modifierprofil')

        if phone == "000 000-0000" or phone == "":
            phone = None
        
        if address == "":
            address = None

        if city == "":
            address = None
        
        if postalCode == "":
            postalCode = None
        
        if region == "":
            region == None

        if country == "":
            country = None
        
        myuser.first_name = fname
        myuser.last_name = lname
        myuser.email = email
        myuser.username = email
        myuser.phone = phone
        myuser.address = address
        myuser.city = city
        myuser.postal_code = postalCode
        myuser.region = region
        myuser.country = country

        try:
            myuser.save()
            messages.success(request, "Les modifications on été apporter a votre profil avec succès.")
            return redirect("profil")
        except:
            messages.error(request, "Une erreur est survenue lors de l'enregistrement!")
            return redirect("modifierprofil")

    return render(request, "boutique/modifierprofil.html", {"user" : myuser})

@login_required
def changepw(request):
    user = request.user
    username = user.username

    if request.method == "POST":
        ancienPw = request.POST["password1"]
        nouveauPw1 = request.POST["password2"]
        nouveauPw2 = request.POST["password3"]

        user = authenticate(request, username=username, password=ancienPw)

        if user is not None:
            if nouveauPw1 != nouveauPw2:
                messages.error(request, "Le nouveau mot de passe ne conresponde pas!")
                return redirect("changepw")
            elif len(nouveauPw1) < 10:
                messages.error(request, "Le mot de passe saisi est trop cours")
                return redirect('changepw')
            
            request.user.set_password(nouveauPw1)
            request.user.save()
            messages.success(request, "Le mot de passe a été modifier avec succès.")
            return render(request, "boutique/profil.html", {"user" : user})
        else:
            messages.error(request, "L'ancien mot de passe entrer n'est pas valide!")
            return redirect("changepw")
    
    return render(request, "registration/changepassword.html", {"username" : username})

@login_required
def panier(request):
    infos = Infos.objects.get()
    employees = AuthUser.objects.filter(is_staff=1)
    userId = request.user.pk
    myuser = AuthUser.objects.get(id=userId)
    cart = Cart.objects.filter(fk_user=userId)

    tpsP = infos.info_tps / 100
    tps = 0
    tvqP = infos.info_tvq / 100
    tvq = 0

    priceShipping = 10.00

    subTotal = 0
    total = 0

    for product in cart:
        productUnitePrice = product.cart_unitprice
        productPriceQty = productUnitePrice * product.cart_quantity
        subTotal += productPriceQty


        if product.fk_product.fk_category.category_id != 9595:
            tps = subTotal * tpsP
            tvq = subTotal * tvqP

            total = subTotal + tps + tvq
        else:
            total = subTotal


    allEmployees = []
    for employee in employees:
        if employee.username != "CAISSE":
            allEmployees.append(employee)

    cartIsEmpty = False
    if len(cart) == 0:
        cartIsEmpty = True

    data = {
        "userInfo" : myuser,
        "cart" : cart,
        "cartIsEmpty" : cartIsEmpty,
        "subTotal" : subTotal,
        "tpsP" : infos.info_tps,
        "tps" : tps,
        "tvqP" : infos.info_tvq,
        "tvq" : tvq,
        "total" : total,
        "shippingPrice" : priceShipping,
        "employees" : allEmployees
        }
    
    return render(request, "boutique/panier.html", data)

@login_required
def confirmation_commande(request):
    if request.method == "POST":
        infos = Infos.objects.get()
        userId = request.user.pk
        myuser = AuthUser.objects.get(id=userId)
        cart = Cart.objects.filter(fk_user=userId)

        shippingPrice = 10

        isShipping = False
        if "shipping" in request.POST:
            isShipping = True

        if "useSameAddress" not in request.POST and isShipping:
            shippingAddress = request.POST["shippingAddress"]
            shippingCity = request.POST["city"]
            shippingPostalCode = request.POST["postalCode"]
            shippingRegion = request.POST["region"]
            shippingCountry = request.POST["country"]
        else:
            shippingAddress = myuser.address
            shippingCity = myuser.city
            shippingPostalCode = myuser.postal_code
            shippingRegion = myuser.region
            shippingCountry = myuser.country

        if "recommandation" in request.POST:
            recommandationEmp = request.POST["employee_name"]
        else:
            recommandationEmp = None

        if myuser.address == None:
            messages.error(request, "Vous devez avoir enregistrer une adresse de facturation pour confirmer votre commande!")
            return redirect("panier")

        if shippingAddress == None:
            messages.error(request, "Vous devez saisir une adresse pour confirmer votre commande!")
            return redirect("panier")
        
        regionAvalaible = ["québec", "quebec", "qc"]
        countryAvalaible = ["canada", "ca"]

        if shippingRegion.lower() not in regionAvalaible or shippingCountry.lower() not in countryAvalaible:
            messages.error(request, "Aucune livraison ou commande ne peux être effectuer à l'extérieur du Québec!")
            return redirect("panier")
        
        tpsP = infos.info_tps / 100
        tps = 0
        tvqP = infos.info_tvq / 100
        tvq = 0

        subTotal = 0
        total = 0

        for product in cart:
            productUnitePrice = product.cart_unitprice
            productPriceQty = productUnitePrice * product.cart_quantity
            subTotal += productPriceQty


            if product.fk_product.fk_category.category_id != 9595:
                tps = subTotal * tpsP
                tvq = subTotal * tvqP

                total = subTotal + tps + tvq
            else:
                total = subTotal

        data = {
            "isShipping" : isShipping,
            "shippingAddress" : shippingAddress,
            "shippingCity" : shippingCity,
            "shippingPostalCode" : shippingPostalCode,
            "shippingRegion" : shippingRegion,
            "shippingCountry" : shippingCountry,
            "recommandationEmp" : recommandationEmp,
            "cart" : cart,
            "userInfo" : myuser,
            "subTotal" : subTotal,
            "tpsP" : infos.info_tps,
            "tps" : tps,
            "tvqP" : infos.info_tvq,
            "tvq" : tvq,
            "total" : total,
            "shippingPrice" : shippingPrice
            }

        return render(request, "boutique/confirm-commande.html", data)
    
    return redirect("panier")

@login_required
def finalizePayment(request):
    userId = request.user.pk
    myuser = AuthUser.objects.get(id=userId)
    paymentMethod = PaymentMethod.objects.get(paymet_id=7)
    cart = Cart.objects.filter(fk_user=userId)

    if request.method == "POST":
        subtotal = request.POST["subtotal"]
        tps = request.POST["tps"]
        tvq = request.POST["tvq"]
        total = request.POST["total"]
        shippingFullAddress = request.POST["shippingFullAddress"]
        recommandationEmp = request.POST["recommandationEmp"]

        if recommandationEmp == "None":
            recommandationEmp = None
        else:
            empName = recommandationEmp.split()
            recommandationEmp = AuthUser.objects.get(first_name=empName[0], last_name=empName[1])

        isShipping = False

        if "shipping" in request.POST:
            isShipping = True

        if isShipping:
            status = "En attente d'expédition"
        else:
            shippingFullAddress = None
            status = "En attente de ramassage"

        invoice = Invoices(
            fk_user = myuser,
            invoice_delivery_address = shippingFullAddress,
            invoice_total = total,
            invoice_tps = tps,
            invoice_tvq = tvq,
            invoice_status = status,
            invoice_location = "En ligne",
            fk_paymentmethod = paymentMethod,
            fk_emp = recommandationEmp
        )

        invoice.save()

        for product in cart:
            invdet = InvoiceDetails(
                fk_order = invoice,
                fk_product = product.fk_product,
                fk_promo = product.fk_promo,
                invdet_quantity = product.cart_quantity,
                invdet_unitprice = product.cart_unitprice
            )

            invdet.save()

        for productInCart in cart:
            product = Products.objects.get(prod_id=productInCart.fk_product.prod_id)
            product.prod_stock = product.prod_stock - productInCart.cart_quantity
            product.save()
            productInCart.delete()

        info = Infos.objects.get()
        creditPond = info.info_credits_ponderation
        creditsToAdd = float(subtotal) * (creditPond / 100)
        creditsToAdd = creditsToAdd * 100

        credit = Credits(
            fk_invoice = invoice,
            fk_user = myuser,
            credit_event = creditsToAdd
        )

        credit.save()
        return redirect("sendinvoice", invoice.invoice_id)

    return redirect("boutique-index")

def generate_giftcode(giftcard_balance):
    charset = string.ascii_uppercase + string.digits[1:]
    giftcard_code = ''.join(random.choice(charset) for _ in range(6))
    creation_date = datetime.now()

    while Giftcards.objects.filter(gift_code=giftcard_code).exists():
        giftcard_code = ''.join(random.choice(charset) for _ in range(6))
    giftcard = Giftcards.objects.create(gift_code=giftcard_code, gift_initial_value=giftcard_balance,
                                            gift_creationdate=creation_date)
       
    return giftcard_code, giftcard_balance, creation_date

@login_required
def sendinvoice(request, invoice_id):
    now = datetime.now()
    invoice = get_object_or_404(Invoices, invoice_id=invoice_id)
    infos = get_object_or_404(Infos, info_id=1)
    credits = get_object_or_404(Credits, fk_invoice=invoice_id, credit_event__gte=0)
    related_products = InvoiceDetails.objects.filter(fk_order=invoice_id, fk_product__isnull=False)
    related_services = InvoiceDetails.objects.filter(fk_order=invoice_id, fk_service__isnull=False)   
    sum_credit_events = Credits.objects.filter(fk_user=invoice.fk_user).aggregate(Sum('credit_event'))
    subtotal = invoice.invoice_total - (invoice.invoice_tps + invoice.invoice_tvq)

    if invoice.invoice_delivery_address != None:
        subtotal -= 10

    id = request.user.pk
    client_info = get_object_or_404(AuthUser, id=id)
    subject = f"Confirmation de commmande - Facture #{invoice.invoice_id}"
    from_email = settings.EMAIL_HOST_USER
    to_email = [client_info.email]

    giftcard_code = ""
    giftcard_balance = ""
    creation_date = ""
    isGiftcard = False

    giftCards = []

    for product in related_products:
        if product.fk_product.fk_category.category_id == 9595:
            isGiftcard = True
            count = 0
            while count < product.invdet_quantity:
                giftcard_code, giftcard_balance, creation_date = generate_giftcode(product.invdet_unitprice)
                giftCards.append({"giftcard_code" : giftcard_code, "giftcard_balance" : giftcard_balance, "creation_date" : creation_date})
                count += 1

 
    html_content = render_to_string('print_invoice.html', {
        "invoice": invoice,
        "related_products": related_products,
        "related_services": related_services,
        "infos": infos,
        "credits" : credits,
        'sum_credit_events': sum_credit_events,
        'now': now,
        "subtotal": subtotal,
        "isGiftcard": isGiftcard,
        "allGiftCards": giftCards,
        "creation_date": creation_date
    })
 
    email = EmailMultiAlternatives(subject, strip_tags(html_content), from_email, to_email)
    email.attach_alternative(html_content, "text/html")  
 
    # Send the email
    email.send(fail_silently=True)

    messages.success(request, "Paiement effectuer avec succès. Une confirmation par courriel vous a été envoyer.")
    return redirect("profil")

@login_required
def add_to_cart(request, productId):

    if request.method == "POST":
        userId = request.user.pk
        myuser = AuthUser.objects.get(id=userId)
        quantity = request.POST["qty"]
        product = get_object_or_404(Products, prod_id=productId)
        cart, created = Cart.objects.get_or_create(fk_user=myuser, fk_product=product)

        if int(quantity) < 1:
            messages.error(request, "Vous ne pouvez pas entrer une valeur négative à la quantité!")
            return redirect(reverse('produit-info', kwargs={"productId" : productId}))


        promotions = Promotions.objects.all()
        currentDay = datetime.now()

        isPromo = False

        for promo in promotions:
            if currentDay.date() < promo.promo_dateend and currentDay.date() >= promo.promo_datestart and (product.fk_category == promo.fk_category or product.fk_company == promo.fk_company):

                promoDiscount = promo.promo_discount / 100
                priceDiscount = product.prod_price * promoDiscount
                newPrice = product.prod_price - priceDiscount

                promoId = Promotions.objects.get(promo_id=promo.promo_id)
                isPromo = True

        if created:
            cart.cart_quantity = quantity
        else:
            cart.cart_quantity = int(cart.cart_quantity) + int(quantity)

        if isPromo:
            cart.fk_promo = promoId
            cart.cart_unitprice = round(newPrice, 2)
        else:
            cart.cart_unitprice = round(product.prod_price, 2)

        cart.save()

    return redirect('produits')

@login_required
def removeprodcart(request, cartId):
    cart = get_object_or_404(Cart, cart_id=cartId)
    cart.delete()
    return redirect('panier') 

@login_required
def addprodcart(request, cartId):
    cart = get_object_or_404(Cart, cart_id=cartId)
    cart.cart_quantity += 1
    cart.save()
    return redirect('panier')
 
@login_required
def reducprodcart(request, cartId):
    cart = get_object_or_404(Cart, cart_id=cartId)
    cart.cart_quantity -= 1
    cart.save()
    return redirect('panier')

@login_required
def deleteaccount(request):
    userId = request.user.pk
    myuser = AuthUser.objects.get(id=userId)
    myuser.deleted_user = 1
    myuser.is_active = 0
    myuser.save()

    logout(request)
    return redirect('boutique-index')

@login_required
def add_review(request, productId):
    product = get_object_or_404(Products, prod_id=productId)
    currentDay = datetime.now()

    if request.method == "POST":
        rating = request.POST["rating"]
        message = request.POST["message"]

        userId = request.user.pk
        myuser = AuthUser.objects.get(id=userId)

        if int(rating) > 5:
            rating = 5
        elif int(rating) < 1:
            rating = 1

        review = ProductsReviews(
            fk_product = product,
            fk_user = myuser,
            review_date = currentDay.date(),
            review_rating = int(rating),
            review_message = message
        )

        review.save()

    return redirect('produit-info', productId)

@login_required
def review_service(request, servId):
    service = get_object_or_404(Services, serv_id=servId)

    data = {"service" : service}

    return render(request, "boutique/service_review.html", data)

@login_required
def add_review_service(request, servId):
    currentDay = datetime.now()
    service = get_object_or_404(Services, serv_id=servId)

    if request.method == "POST":
        rating = request.POST["rating"]
        message = request.POST["message"]

        userId = request.user.pk
        myuser = AuthUser.objects.get(id=userId)

        if int(rating) > 5:
            rating = 5
        elif int(rating) < 1:
            rating = 1

        review = ServicesReviews(
            fk_service = service,
            fk_user = myuser,
            review_message = message,
            review_rating = int(rating),
            review_date = currentDay.date(),
        )

        review.save()

    return redirect('profil')