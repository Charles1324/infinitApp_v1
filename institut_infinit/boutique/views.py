from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import *
from .forms import *
from django.contrib.auth.hashers import make_password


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



def inscription(request):
    treatments = Treatments.objects.all()
    userRegister = None

    if request.method == 'POST':
        form = UserRegisterForm(request.POST, instance=userRegister)
        if form.is_valid():
            userRegister = form.save(commit=False)

            original_variable = request.POST.get("password")
            encrypted_variable = make_password(original_variable, hasher='pbkdf2_sha256')

            userRegister.password = encrypted_variable
            
            userRegister.save()
            return redirect("connexion")
        else:
            print(form.errors)
    else:
        form = UserRegisterForm(instance=userRegister)

    data = {"treatments" : treatments, "form" : form}
    return render(request, "registration/inscription.html", data)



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