from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import *
from .forms import *
from django.contrib.auth.hashers import make_password

# from django.http import HttpResponse
# from django.contrib.auth import login, authenticate
# from django.contrib.sites.shortcuts import get_current_site
# from django.utils.encoding import force_bytes, force_str
# from django.utils.http import urlsafe_base64_decode, urlsafe_base64_decode
# from django.template.loader import render_to_string
# from .tokens import account_activation_token
# #from django.contrib.auth.models import User
# from django.core.mail import EmailMessage

from django.conf import settings
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.mail import EmailMessage, send_mail
from django.contrib.sites.shortcuts import get_current_site
from django.template.loader import render_to_string
from django.utils.http import urlsafe_base64_decode, urlsafe_base64_encode
from django.utils.encoding import force_bytes, force_str
from django.contrib.auth import authenticate, login, logout
from .tokens import generate_token


def index(request):
    treatments = Treatments.objects.all()

    servicesOnHome = Services.objects.filter(serv_homepage=1)
    productsOnHome = Products.objects.filter(prod_homepage=1)
    
    data = {"treatments" : treatments, "servicesOnHome" : servicesOnHome, "productsOnHome" : productsOnHome}
    return render(request, "boutique/index.html", data)

def produits(request):
    treatments = Treatments.objects.all()
    products = Products.objects.all()

    suppliers = Suppliers.objects.all()
    categorys = ProductsCategories.objects.all()
    
    data = {"products" : products, "treatments" : treatments, "suppliers" : suppliers, "categorys" : categorys}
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
    faqs = Faq.objects.all()

    data = {"treatments" : treatments, "faqs" : faqs}
    return render(request, "boutique/faq.html", data)

def apropos(request):
    treatments = Treatments.objects.all()
    nbPage = len(AuthUser.objects.filter(is_staff=1)) / 4
    print(nbPage)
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

    data = {"treatments" : treatments, "sectionEmployees" : sectionEmployees, "nbPage" : nbPage, "sectionAchivements" : sectionAchivements}
    return render(request, "boutique/apropos.html", data)

def contact(request):
    treatments = Treatments.objects.all()

    data = {"treatments" : treatments}
    return render(request, "boutique/contact.html", data)

def connexion(request):
    treatments = Treatments.objects.all()

    data = {"treatments" : treatments}
    return render(request, "boutique/connexion.html", data)



# def inscription(request):
#     treatments = Treatments.objects.all()
#     userRegister = None

#     if request.method == 'POST':
#         form = UserRegisterForm(request.POST, instance=userRegister)
#         if form.is_valid():
#             userRegister = form.save(commit=False)

#             original_variable = request.POST.get("password")
#             encrypted_variable = make_password(original_variable, hasher='pbkdf2_sha256')

#             userRegister.password = encrypted_variable
            
#             userRegister.save()
#             return redirect("connexion")
#         else:
#             print(form.errors)
#     else:
#         form = UserRegisterForm(instance=userRegister)

#     data = {"treatments" : treatments, "form" : form}
#     return render(request, "registration/inscription.html", data)

# def inscription(request):
#     treatments = Treatments.objects.all()
#     if request.method == "POST":
#         form = SignupForm(request.POST)
#         if form.is_valid():
#             user = form.save(commit=False)
#             user.is_active = False
#             user.save()
#             current_site = get_current_site(request)
#             mail_subject = "activation du compte."
#             message = render_to_string("acc_active_email.html", {
#                 "user" : user,
#                 "domain" : current_site.domain,
#                 "uid" : user.pk,
#                 "token" : account_activation_token.make_token(user),
#             })
#             to_email = form.cleaned_data.get("email")
#             email = EmailMessage(
#                 mail_subject, message, to=[to_email]
#             )
#             email.send()
#             return HttpResponse("Veuillez confirmer votre courriel pour terminer l'inscription.")
#     else:
#         form = SignupForm()

#     data = {"treatments" : treatments, "form" : form}
#     return render(request, "registration/inscription.html", data)

# def activate(request, uidb64, token):
#     try:
#         uid = force_str(urlsafe_base64_decode(uidb64))
#         user = User.objects.get(pk=uid)
#     except(TypeError, ValueError, OverflowError, AuthUser.DoesNotExist):
#         user = None
    
#     if user is not None and account_activation_token.check_token(user, token):
#         user.is_active = True
#         user.save()
#         login(request, user)
#         #return redirect("boutique-index")
#         return HttpResponse("Merci d'avoir confirmer votre courriel. Vous pouvez maintenant vous connecté.")
#     else:
#         return HttpResponse("Le lien d'activation n'est pas valide. Veuillez nous contacter en cas de besoin pour plus d'information.")

def inscription(request):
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
        
        if fname.strip() == "" or lname.strip() == "" or email.strip() == "" or pass1.strip() == "" or pass2.strip() == "":
            messages.error(request, "Veuillez remplire tout les champs pour terminer l'inscription!")
            return redirect('inscription')
    
        myuser = User.objects.create_user(username, email, pass1)
        myuser.first_name = fname
        myuser.last_name = lname
        myuser.is_active = False
        myuser.save()

        subject = "Bienvenue sur la boutique en ligne d'Institut Infini-T!"
        message = f"Bonjour {myuser.first_name}!\n\nMerci de vous enregistrer sur notre site."
        from_email = settings.EMAIL_HOST_USER
        to_list = [myuser.email]
        send_mail(subject, message, from_email, to_list, fail_silently=True)

        current_site = get_current_site(request)
        email_subject = "Confirmation de votre courriel - Institut Infini-T"
        message2 = render_to_string("email_confirmation.html", {
            "name" : myuser.first_name,
            "domain" : current_site.domain,
            "uid" : urlsafe_base64_encode(force_bytes(myuser.pk)),
            "token" : generate_token.make_token(myuser)
        })

        email = EmailMessage(
            email_subject,
            message2,
            settings.EMAIL_HOST_USER,
            [myuser.email]
        )

        send_mail(email_subject, message2, from_email, to_list, fail_silently=True)
        messages.success(request, "Votre compte a été créer avec succès. Veuillez vérifier vos courriel pour confirmer l'activation.")
        return redirect("connexion")
    return render(request, "registration/inscription.html")


def activate(request, uidb64, token):
    try:
        uid = force_str(urlsafe_base64_decode(uidb64))
        myuser = User.objects.get(pk=uid)
    except (TypeError, ValueError, OverflowError, User.DoesNotExist) as e:
        myuser = None
        print(f"erreur : ", e)

    if myuser is not None and generate_token.check_token(myuser, token):
        myuser.is_active = True
        myuser.save()
        login(request, myuser)
        messages.success(request, "Votre compte a été activé avec succès!")
        return redirect("boutique-index")
    else:
        return render(request, "activation_failed.html")
    

def custom_logout(request):
    logout(request)
    return redirect('boutique-index')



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