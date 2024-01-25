from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.admin.views.decorators import staff_member_required
from django.http import HttpResponse
from .models import *
from .forms import InfosForm

# SECTION LOGIN/LOGOUT
def custom_login(request):
    error_message = None

    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None and user.is_staff:
            login(request, user)
            return redirect('admin-sitemanagement')
        elif user is not None and user.is_staff is not True:
            # Denied
            error_message = "Accès non-autorisé"
        else:
            # Denied
            error_message = "Nom d'utilisateur ou mot de passe invalide"

    return render(request, 'registration/login.html', {'error_message': error_message})

def custom_logout(request):
    logout(request)
    return redirect('admin-login')




#SECTION MANAGEMENT INFOS
@staff_member_required
def edit_infos(request):
    infos_instance = get_object_or_404(Infos, info_id=1)

    if request.method == 'POST':
        form = InfosForm(request.POST, instance=infos_instance)
        if form.is_valid() :
            form.save()
            return render(request, 'admin/infos.html', {'infos_instance': infos_instance, 'form': form})
    else:
        form = InfosForm(instance=infos_instance)

    return render(request, 'admin/infos.html', {'infos_instance': infos_instance, 'form': form})








#SECTION SITE MANAGEMENT ( MANAGEMENT DES PAGES DU SITEWEB )
@staff_member_required
def sitemanagement(request):
    return render(request, "admin/sitemanagement.html")










# SECTIONS INVOICES
@staff_member_required
def invoices(request):
    invoices = Invoices.objects.all()
    invoicedetails = InvoiceDetails.objects.all()
    authuser = AuthUser.objects.all()
    paymentmethod = PaymentMethod.objects.all()
    promotions = Promotions.objects.all()
    products = Products.objects.all()
    return render(request, "admin/invoices.html", {'invoices': invoices, 'invoicedetails' : invoicedetails, 'authuser' : authuser, 'paymentmethod' : paymentmethod, 'promotions' : promotions, 'products' : products})

@staff_member_required
def view_invoice(request, invoice_id):
    invoice = get_object_or_404(Invoices, invoice_id=invoice_id)
    related_products = InvoiceDetails.objects.filter(fk_order=invoice_id)
    return render(
        request,
        "admin/view_invoice.html",
        {
            'invoice': invoice,
            'related_products': related_products,
        }
    ) 






# SECTION PRODUITS
@staff_member_required
def products(request):
    products = Products.objects.all()
    productscategories = ProductsCategories.objects.all()
    services = Services.objects.all()
    giftcards = Giftcards.objects.all()
    return render(request, "admin/products.html", {'products': products, 'categories' : productscategories, 'services' : services, 'giftcards' : giftcards})

@staff_member_required
def toggle_product_visibility(request, product_id):
    product = get_object_or_404(Products, prod_id=product_id)
    product.prod_visible = 1 if product.prod_visible == 0 else 0
    product.save()
    return HttpResponse(status=204) #retourne rien!!! <3

@staff_member_required
def toggle_service_visibility(request, service_id):
    service = get_object_or_404(Services, serv_id=service_id)
    service.serv_visible = 1 if service.serv_visible == 0 else 0
    service.save()
    return HttpResponse(status=204) #retourne rien!!! <3