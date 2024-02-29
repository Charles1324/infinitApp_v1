import json
import os, uuid, datetime
from django.conf import settings
from django.contrib import messages
from django.core.mail import send_mail, send_mass_mail, EmailMultiAlternatives
from django.template.loader import render_to_string
from datetime import timedelta
from django.utils import timezone
from django.utils.html import strip_tags
from django.shortcuts import render, redirect, reverse, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.admin.views.decorators import staff_member_required, user_passes_test
from django.http import Http404, HttpRequest, HttpResponse, JsonResponse
from django.db.models import Sum, Count
from .models import *
from .forms import *


def is_superuser(user):
    return user.is_superuser
superuser_required = user_passes_test(is_superuser, login_url='/admin/homepage', redirect_field_name=None)

# SECTION EMAIL
@staff_member_required
def email_shipping(customer_email, invoice_id, invoice_date, customer_name, prixtotal, tpstotal, tvqtotal):
    infos = get_object_or_404(Infos, info_id=1)
    related_products = InvoiceDetails.objects.filter(fk_order=invoice_id, fk_product__isnull=False)
    subject = "Confirmation d'expédition"
    from_email = settings.EMAIL_HOST_USER
    to_email = [customer_email]

    html_content = render_to_string('admin/emailcontent/shipping-confirmation.html', {
        'invoice_id': invoice_id,
        'invoice_date': invoice_date,
        'customer_name': customer_name,
        'related_products': related_products,
        'prixtotal': prixtotal, 
        'tpstotal': tpstotal, 
        'tvqtotal': tvqtotal,
        'infos': infos,
    })

    email = EmailMultiAlternatives(subject, strip_tags(html_content), from_email, to_email)
    email.attach_alternative(html_content, "text/html")  
    email.send(fail_silently=True)

    return HttpResponse(status=204) #retourne rien!!! <3  -- A verifier ici on pourrait renvoyer une confirmation dans sur la page pour afficher que le email a bien ete envoyer

@staff_member_required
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
    email.send(fail_silently=True)
    return HttpResponse(status=204) #retourne rien!!! <3 -- A verifier ici on pourrait renvoyer une confirmation dans sur la page pour afficher que le email a bien ete envoyer

@staff_member_required
def send_promos_emails(request, promo_id):
    infos = get_object_or_404(Infos, info_id=1)
    promo = get_object_or_404(Promotions, promo_id=promo_id)
    subject = "Une nouvelle promotion, pour vous!"
    from_email = settings.EMAIL_HOST_USER
    users_with_new_promo = AuthUser.objects.filter(newpromo=1)

    for user in users_with_new_promo:
        to_email = [user.email]

        html_content = render_to_string('admin/emailcontent/promo-email.html', {
            'promo': promo,
            'infos': infos,
        })

        email = EmailMultiAlternatives(subject, strip_tags(html_content), from_email, to_email)
        email.attach_alternative(html_content, "text/html")
        email.send(fail_silently=True)
        promo.promo_emailsent = 1
        promo.save()

    return redirect('admin-promotions')



# SECTION LOGIN/LOGOUT
def custom_login(request):
    if request.user.is_authenticated and request.user.is_staff:
        return redirect('admin-homepage')

    error_message = None
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)
        if user is not None and user.is_staff:
            login(request, user)
            return redirect('admin-homepage')
        elif user is not None and user.is_staff is not True:
            error_message = "Accès non-autorisé"
        else:
            error_message = "Nom d'utilisateur ou mot de passe invalide"
            
    return render(request, 'registration/login.html', {'error_message': error_message})

def custom_logout(request):
    logout(request)
    return redirect('admin-login')

@staff_member_required
def homepage(request):
    today = timezone.now()
    services = Services.objects.all()
    seven_days_ago = today - timedelta(days=7)
    users = AuthUser.objects.all()
    userspas7days = AuthUser.objects.filter(date_joined__gte=seven_days_ago).count()
    employees = users.filter(is_staff=1).count()
    invoices = Invoices.objects.all()
    invoicesonline = invoices.filter(invoice_status='En Boutique').count()
    invoiceeonsite = invoices.filter(invoice_status='En ligne').count()
    mostusedpaymentmethod = Invoices.objects.values('fk_paymentmethod__paymet_name').annotate(total_count=Count('fk_paymentmethod')).order_by('-total_count').first()
    hours = [str(hour) for hour in range(24)]
    minutes = [str(minute).zfill(2) for minute in range(60)]
    # creation des dossiers, pour eviter des problemes de routage
    os.makedirs(f"media/img/acceuil/", exist_ok=True)
    os.makedirs(f"media/img/achievements/", exist_ok=True)
    os.makedirs(f"media/img/pictures/", exist_ok=True)
    os.makedirs(f"media/img/infos/", exist_ok=True)
    os.makedirs(f"media/img/products/", exist_ok=True)
    os.makedirs(f"media/img/promotions/", exist_ok=True)
    os.makedirs(f"media/img/treatments/", exist_ok=True)
    return render(request, "admin/homepage.html", 
                  {'users': users, 'userspas7days': userspas7days, 'employees': employees, 'invoices': invoices, 'invoicesonline': invoicesonline, 'invoiceeonsite': invoiceeonsite, 'mostusedpaymentmethod': mostusedpaymentmethod,
                   'services': services, 'hours': hours, 'minutes': minutes
                })


#SECTION INFOS
@superuser_required
def edit_infos(request, info_id=None):
    info = get_object_or_404(Infos, info_id=1)
    if request.method == 'POST':
        form = InfosForm(request.POST or None, request.FILES or None, instance=info)
        filepath = f'media/img/infos/'     
        if request.FILES.get('fileinput_img_menu'): # On verifi si le input field est nul, si oui on fait le changement
            handle_uploaded_files(request.FILES['fileinput_img_menu'], 'img_menu.png', filepath) 
        if request.FILES.get('fileinput_img_favicon'):
            handle_uploaded_files(request.FILES['fileinput_img_favicon'], 'img_favicon.ico', filepath) 
        if request.FILES.get('fileinput_img_rapport'):     
            handle_uploaded_files(request.FILES['fileinput_img_rapport'], 'img_rapport.png', filepath)
        if request.FILES.get('fileinput_img_accueil'):     
            handle_uploaded_files(request.FILES['fileinput_img_accueil'], 'img_accueil.png', filepath)
        form.save() 
        info.info_img_menu = 'img_menu.png'            # Ici on inscris le path au complet et le nom du nouveau fichier dans la database 
        info.info_img_favicon = 'img_favicon.ico'      # Ici on inscris le path au complet et le nom du nouveau fichier dans la database 
        info.info_img_rapport = 'img_rapport.png'      # Ici on inscris le path au complet et le nom du nouveau fichier dans la database
        info.info_img_rapport = 'img_accueil.png'      # Ici on inscris le path au complet et le nom du nouveau fichier dans la database  
        info.save()        
        return redirect('admin-infos')
    else:     
        form = InfosForm(instance=info)
    return render(request, 'admin/infos.html', {'info': info, 'form': form})


#SECTION POLITIQUE
@superuser_required
def edit_politique(request):
    info = get_object_or_404(Infos, info_id=1)
    if request.method == 'POST':
        form = PolitiqueForm(request.POST, instance=info)
        form.save()       
        return redirect('admin-politique')
    else:     
        form = PolitiqueForm(instance=info)
    return render(request, 'admin/politique.html', {'info': info, 'form': form})


#SECTION ABOUTUS
@superuser_required
def edit_aboutus(request):
    info = get_object_or_404(Infos, info_id=1)
    if request.method == 'POST':
        form = AboutusForm(request.POST, instance=info)
        form.save()       
        return redirect('admin-aboutus')
    else:     
        form = AboutusForm(instance=info)
    return render(request, 'admin/aboutus.html', {'info': info, 'form': form})




#SECTION MANAGEMENT HOMEPAGE
@superuser_required
def sitemanagement_home(request):
    promotions = Promotions.objects.all()
    services = Services.objects.all()
    if request.method == 'POST':
        form = PolitiqueForm(request.POST)
        form.save()       
        return redirect('admin-politique')
    else:     
        form = PolitiqueForm()
    return render(request, 'admin/sitemanagement-homepage.html', {'promotions': promotions, 'services': services, 'form': form})


@superuser_required
def toggle_service_visibility_homepage(request, serv_id):
    service = get_object_or_404(Services, serv_id=serv_id)
    service.serv_homepage = 1 if service.serv_homepage == None else None
    service.save()
    return HttpResponse(status=204) #retourne rien!!! <3

@superuser_required
def toggle_promotion_visibility_homepage(request, promo_id):
    promotion = get_object_or_404(Promotions, promo_id=promo_id)
    promotion.promo_homepage = 1 if promotion.promo_homepage == None else None
    promotion.save()
    return HttpResponse(status=204) #retourne rien!!! <3


@superuser_required
def view_sitemanagement_homeimages(request):
    homeimgs = InfosImgAcceuil.objects.all()  
    return render(request, "admin/view_homepageimg.html", {'homeimgs': homeimgs})

@superuser_required
def edit_sitemanagement_homeimages(request):
    if request.method == 'POST':
        form = HomeImagesForm(request.POST, request.FILES)
        if request.FILES.get('fileinput_img_path'):
            random_str = str(uuid.uuid4())
            filename = f'{random_str}_{request.FILES["fileinput_img_path"].name}'
            filepath = 'media/img/acceuil/'
            handle_uploaded_files(request.FILES['fileinput_img_path'], filename, filepath)
            homeimg = form.save(commit=False)
            homeimg.img_path = f'{filepath}{filename}'
            homeimg.save()
        if form.is_valid():
            form.save()
            return redirect('view_sitemanagement_homeimages')
    else:
        form = HomeImagesForm() 
    return render(request, 'admin/edit_homepageimg.html', {'form': form})

@superuser_required
def permanent_remove_homeimg(request, img_id):
    homeimg = get_object_or_404(InfosImgAcceuil, img_id=img_id)
    handle_remove_files(homeimg.img_path)
    homeimg.delete()
    return HttpResponse(status=204) #retourne rien!!! <3


# SECTION faq
@superuser_required
def faqs(request):
    faqs = Faq.objects.all()  
    return render(request, "admin/faqs.html", {'faqs': faqs})

@superuser_required
def edit_faq(request, id=None):
    if id is not None:
        faq = get_object_or_404(Faq, id=id)
    else:
        faq = None
    form = FAQForm(request.POST or None, instance=faq)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('admin-faqs')
    return render(request, 'admin/edit_faq.html', {'faq': faq, 'form': form})

@superuser_required
def permanent_remove_faq(request, id):
    faq = get_object_or_404(Faq, id=id)
    faq.delete()
    return redirect('admin-faqs') 

# SECTION FOURNISSEURS
@superuser_required
def suppliers(request):
    suppliers = Suppliers.objects.all()  
    return render(request, "admin/suppliers.html", {'suppliers': suppliers})

@superuser_required
def toggle_supplier_visibility(request, sup_id):
    supplier = get_object_or_404(Suppliers, sup_id=sup_id)
    supplier.sup_visible = 1 if supplier.sup_visible == None else None
    supplier.save()
    if supplier.sup_visible is None:
        Products.objects.filter(fk_company=sup_id).update(prod_visible=0)
    else:
        Products.objects.filter(fk_company=sup_id).update(prod_visible=1)
    return HttpResponse(status=204) #retourne rien!!! <3


@superuser_required
def edit_supplier(request, sup_id=None):
    if sup_id is not None:
        supplier = get_object_or_404(Suppliers, sup_id=sup_id)
        products = supplier.products_set.all()  
    else:
        supplier = None
        products = None
    form = SupplierForm(request.POST or None, instance=supplier)
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            return redirect('admin-suppliers')
    return render(request, 'admin/edit_supplier.html', {'supplier': supplier, 'products': products, 'form': form})


@superuser_required
def permanent_remove_supplier(request, sup_id):
    supplier = get_object_or_404(Suppliers, sup_id=sup_id)
    supplier.delete()
    return redirect('admin-suppliers') 

@superuser_required
def permanent_remove_supplier_with_products(request, sup_id):
    Products.objects.filter(fk_company=sup_id).update(fk_company=9595, prod_deleted=1, prod_visible=0) #Ici on assigne le fk_company a une autre compagnie, ici 9595 = institut_infinit
    supplier = get_object_or_404(Suppliers, sup_id=sup_id)
    supplier.delete()
    return redirect('admin-suppliers')

# SECTIONS INVOICES
@superuser_required
def invoices(request):
    invoices = Invoices.objects.all()
    invoicedetails = InvoiceDetails.objects.all()
    authuser = AuthUser.objects.all()
    paymentmethod = PaymentMethod.objects.all()
    promotions = Promotions.objects.all()
    products = Products.objects.all()
    return render(request, "admin/invoices.html", {'invoices': invoices, 'invoicedetails' : invoicedetails, 'authuser' : authuser, 'paymentmethod' : paymentmethod, 'promotions' : promotions, 'products' : products})

@superuser_required
def complete_invoice(request, invoice_id, sendmail):
    now = datetime.date.today()
    invoice = get_object_or_404(Invoices, invoice_id=invoice_id)
    invoice.invoice_status = 'Completé'
    invoice.invoice_expe_date = now
    invoice.save()
    if invoice.invoice_status == 'Completé' and sendmail.lower() == 'true':
        user_fname_lname = invoice.fk_user.first_name.capitalize() + " " + invoice.fk_user.last_name.capitalize()
        email_shipping(invoice.fk_user.email, invoice_id, invoice.invoice_date, user_fname_lname, invoice.invoice_total, invoice.invoice_tps, invoice.invoice_tvq)
    return HttpResponse(status=204) #retourne rien!!! <3

@superuser_required
def cancel_invoice(request, invoice_id):
    invoice = get_object_or_404(Invoices, invoice_id=invoice_id)
    invoicedet = InvoiceDetails.objects.filter(fk_order=invoice.invoice_id)
    promotions = Promotions.objects.all()
    related_products = InvoiceDetails.objects.filter(fk_order=invoice_id, fk_product__isnull=False)
    related_services = InvoiceDetails.objects.filter(fk_order=invoice_id, fk_service__isnull=False)
    invoice.invoice_status = 'Annulé'
    invoice.save()
    for invoicedetail in invoicedet:
        if invoicedetail.fk_product is not None:
            product = invoicedetail.fk_product
            product.prod_stock += invoicedetail.invdet_quantity
            product.save()
            invoicedetail.delete()     
    return render(request, "admin/view_invoice.html",{'invoice': invoice,'related_products': related_products, 'related_services': related_services, 'invoicedet': invoicedet, 'promotions': promotions}) 

@superuser_required
def view_invoice(request, invoice_id):
    invoice = get_object_or_404(Invoices, invoice_id=invoice_id)
    invoicedet = InvoiceDetails.objects.filter(fk_order=invoice.invoice_id)
    promotions = Promotions.objects.all()
    related_products = InvoiceDetails.objects.filter(fk_order=invoice_id, fk_product__isnull=False)
    related_services = InvoiceDetails.objects.filter(fk_order=invoice_id, fk_service__isnull=False)
    return render(request, "admin/view_invoice.html",{'invoice': invoice,'related_products': related_products, 'related_services': related_services, 'invoicedet': invoicedet, 'promotions': promotions}) 

@superuser_required
def print_invoices(request, invoice_id):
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

    printconfirmation = True
    return render(request, "admin/printform/print_invoice.html",{'invoice': invoice,'related_products': related_products, 'related_services': related_services, 'infos': infos, 'now': now, 'credits': credits, 'subtotal': subtotal, 'printconfirmation': printconfirmation, 'spentcreditsindollar': spentcreditsindollar, 'giftcardtransvalue': giftcardtransvalue, 'balancedue': balancedue})

@superuser_required
def view_print_invoice(request, invoice_id):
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

    printconfirmation = False
    return render(request, "admin/printform/print_invoice.html",{'invoice': invoice,'related_products': related_products, 'related_services': related_services, 'infos': infos, 'now': now, 'credits': credits, 'subtotal': subtotal, 'printconfirmation': printconfirmation, 'spentcreditsindollar': spentcreditsindollar, 'giftcardtransvalue': giftcardtransvalue, 'balancedue': balancedue})

@superuser_required
def permanent_remove_invoice(request, invoice_id):
    invoice = get_object_or_404(Invoices, invoice_id=invoice_id)
    invoice.delete()
    return redirect('admin-invoices') 

# SECTION ACCOUNTS
@superuser_required
def users(request):
    users = AuthUser.objects.filter(deleted_user=None)
    invoices = Invoices.objects.filter(fk_user__in=users)
    return render(request, "admin/users.html", {'users': users, 'invoices': invoices})

@superuser_required
def view_user(request, id):
    user = AuthUser.objects.get(pk=id)
    invoices = Invoices.objects.filter(fk_user=user)
    sum_credit_events = Credits.objects.filter(fk_user=id).aggregate(Sum('credit_event'))
    return render(request, "admin/view_user.html", {'user': user, 'invoices': invoices, 'sum_credit_events': sum_credit_events})


@superuser_required
def toggle_user_delete(request, id):
    user = get_object_or_404(AuthUser, id=id)
    user.deleted_user = 1 if user.deleted_user is None else None
    user.save()
    return HttpResponse(status=204) #retourne rien!!! <3

@superuser_required
def toggle_user_active(request, id):
    user = get_object_or_404(AuthUser, id=id)
    user.is_active = not user.is_active
    user.save()
    return HttpResponse(status=204) #retourne rien!!! <3

# SECTION EMPLOYEES
@superuser_required
def employees(request):
    users = AuthUser.objects.filter(is_staff=1)
    return render(request, "admin/employees.html", {'users': users})

@superuser_required
def view_employee(request, id):
    # Si le dossier n'existe pas on va le creer
    user_folder_path = f"media/img/pictures/{id}/"
    os.makedirs(user_folder_path, exist_ok=True)

    user = AuthUser.objects.get(pk=id)
    invoices = Invoices.objects.filter(fk_emp=user, invoicedetails__fk_service__isnull=False).distinct()
    invoicedets = InvoiceDetails.objects.filter(fk_order__in=invoices).select_related('fk_service')
    services = Services.objects.all()
    return render(request, "admin/view_employee.html", {'user': user,'invoices': invoices,'invoicedets': invoicedets,'services': services,})

@superuser_required
def add_credits(request, id, credit_events):
    user = AuthUser.objects.get(id=id)
    add_credits = Credits(fk_user=user, credit_event=credit_events)
    add_credits.save()
    return redirect(reverse('view_user', args=[id]))


@superuser_required
def edit_employee(request, id):
    # Si le dossier n'existe pas on va le creer
    user_folder_path = f"media/img/pictures/{id}/"
    os.makedirs(user_folder_path, exist_ok=True)
    user = get_object_or_404(AuthUser, id=id)
    services = Services.objects.all()
    emp_services = ServicesByEmp.objects.filter(fk_user=id) 
    emp_service_ids = [service.fk_service_id for service in emp_services]
    form = EmployeeForm(request.POST or None, instance=user)
    images_folder = f"media/img/pictures/{id}/"      
    user_images = [f for f in os.listdir(images_folder) if os.path.isfile(os.path.join(images_folder, f))] 
    if request.method == 'POST':
        if form.is_valid():
            form.save()
            user.username = form.cleaned_data.get('email')
            user.save()
            return redirect('view_employee', id=id)
    return render(request, 'admin/edit_employee.html', {'user': user, 'form': form, 'user_images': user_images, 'emp_service_ids': emp_service_ids, 'services': services})

@superuser_required
def add_serviceemployee(request, id, serv_id):
    userid = get_object_or_404(AuthUser, id=id)
    serviceid = get_object_or_404(Services, serv_id=serv_id)
    add_service_emp = ServicesByEmp(fk_user=userid, fk_service=serviceid)
    add_service_emp.save()
    return redirect('edit_employee', id=id)
    

@superuser_required
def remove_serviceemployee(request, id, serv_id):
    userid = get_object_or_404(AuthUser, id=id)
    serviceid = get_object_or_404(Services, serv_id=serv_id)
    rem_service_emp = ServicesByEmp.objects.filter(fk_user=userid, fk_service=serviceid)
    rem_service_emp.delete()
    return redirect('edit_employee', id=id)

@superuser_required
def add_employee(request, id):
    user = get_object_or_404(AuthUser, id=id)
    user.is_staff = 1 
    user.save()
    return HttpResponse(status=204) #retourne rien!!! <3

@superuser_required
def remove_employee(request, id):
    user = get_object_or_404(AuthUser, id=id)
    user.is_staff = 0 
    user.save()
    return HttpResponse(status=204) #retourne rien!!! <3

@superuser_required
def remove_emp_picture(request, path, id):
    filepath = f'media/img/pictures/{id}/{path}'
    handle_remove_files(filepath)
    return redirect('edit_employee', id=id)


# SECTION CARTE CADEAU
@superuser_required
def giftcards(request):
    giftcards = Giftcards.objects.all()
    for giftcard in giftcards:
        giftcardtransactions = GiftcardsTransactions.objects.filter(fk_giftcard=giftcard.giftcard_id)
        giftt_event_sum = giftcardtransactions.aggregate(Sum('giftt_event'))['giftt_event__sum']
        total_gift_balance = giftcard.gift_initial_value - giftt_event_sum if giftt_event_sum is not None else giftcard.gift_initial_value
        giftcard.total_gift_balance = total_gift_balance
    return render(request, "admin/giftcards.html", {'giftcards': giftcards})

@superuser_required
def view_giftcard(request, giftcard_id):
    giftcard = get_object_or_404(Giftcards, giftcard_id=giftcard_id)
    giftcardtransactions = GiftcardsTransactions.objects.filter(fk_giftcard=giftcard_id)
    giftt_event_sum = giftcardtransactions.aggregate(Sum('giftt_event'))['giftt_event__sum']
    total_gift_balance = giftcard.gift_initial_value - giftt_event_sum if giftt_event_sum is not None else giftcard.gift_initial_value
    invoice_ids = giftcardtransactions.values_list('fk_invoice', flat=True)
    invoices = Invoices.objects.filter(invoice_id__in=invoice_ids)
    user_ids = invoices.values_list('fk_user', flat=True)
    users = AuthUser.objects.filter(id__in=user_ids)
    return render(request, "admin/view_gctrans.html", {'giftcard': giftcard,'giftcardtransactions': giftcardtransactions,'invoices': invoices,'users': users,'total_gift_balance': total_gift_balance,})

# SECTION PRODUITS CATEGORY
@superuser_required
def edit_category(request, category_id=None):
    related_products = None  
    
    if category_id is not None:
        category = get_object_or_404(ProductsCategories, category_id=category_id)
        related_products = Products.objects.filter(fk_category=category_id)
    else:
        category = None
    
    if request.method == 'POST':
        form = ProductCategoryForm(request.POST or None, instance=category)
        if form.is_valid():
            form.save()
        return redirect('admin-products')
    else:
        form = ProductCategoryForm(instance=category)
    
    return render(request, 'admin/edit_category.html', {'category': category, 'form': form, 'related_products': related_products})


# SECTION SERVICES
@superuser_required
def edit_service(request, serv_id=None):
    reviews = None
    if serv_id is not None:
        service = get_object_or_404(Services, serv_id=serv_id)
        reviews = ServicesReviews.objects.filter(fk_service=serv_id)
    else:
        service = None

    if request.method == 'POST':
        form = ServiceForm(request.POST or None, request.FILES or None, instance=service)
        form.save()
        return redirect('admin-products')
    else:
        new_reviewcount = 0
        if reviews is not None: 
            new_reviewcount = reviews.filter(review_new=1).count()
        form = ServiceForm(instance=service)

    return render(request, 'admin/edit_service.html', {'service': service, 'form': form, 'new_reviewcount': new_reviewcount})

@superuser_required
def add_service_achievements(request, fk_service):
    if request.method == 'POST':
        form = AchievementsForm(request.POST, request.FILES)
        if form.is_valid():
            achievement = form.save(commit=False)
            if 'fileinput_achiev_image' in request.FILES:
                random_str = str(uuid.uuid4())
                filename = f'{random_str}_{request.FILES["fileinput_achiev_image"].name}'
                filepath = 'media/img/achievements/'
                handle_uploaded_files(request.FILES['fileinput_achiev_image'], filename, filepath)
                achievement.achiev_image = f'{filepath}{filename}'
                achievement.fk_service_id = fk_service
                achievement.save()
                return redirect('view_service_achievements', fk_service=fk_service)
    else:
        form = AchievementsForm(initial={'fk_service': fk_service}) 
    return render(request, 'admin/add_achievements.html', {'form': form, 'fk_service': fk_service})

@superuser_required
def view_service_achievements(request, fk_service):
    homeimgs = Achievements.objects.filter(fk_service=fk_service) 
    return render(request, "admin/view_achievements.html", {'homeimgs': homeimgs, 'fk_service': fk_service})


@superuser_required
def permanent_remove_achievimg(request, id):
    achievements = get_object_or_404(Achievements, id=id)
    handle_remove_files(achievements.achiev_image)
    achievements.delete()
    return HttpResponse(status=204) #retourne rien!!! <3


@superuser_required
def permanent_remove_service(request, serv_id):
    service = get_object_or_404(Services, serv_id=serv_id)
    related_achievs = Achievements.objects.filter(fk_service=serv_id)
    related_reviews = ServicesReviews.objects.filter(fk_service=serv_id)
    related_emp_services = ServicesByEmp.objects.filter(fk_service=serv_id)
    for related_achiev in related_achievs:
        handle_remove_files(related_achiev.achiev_image)
        related_achiev.delete()
    for related_emp_service in related_emp_services:
        related_emp_service.delete()
    for related_review in related_reviews:
        related_review.delete()
    service.delete()
    return redirect('admin-products') 


# SECTION PRODUITS
@superuser_required
def products(request):
    products = Products.objects.all().order_by('prod_name')
    productscategories = ProductsCategories.objects.all()
    services = Services.objects.all()
    return render(request, "admin/products.html", {'products': products, 'categories' : productscategories, 'services' : services})

@superuser_required
def toggle_product_visibility(request, product_id):
    product = get_object_or_404(Products, prod_id=product_id)
    product.prod_visible = 1 if product.prod_visible == 0 else 0
    product.save()
    return HttpResponse(status=204) #retourne rien!!! <3

@superuser_required
def toggle_product_visibility_home(request, product_id):
    product = get_object_or_404(Products, prod_id=product_id)
    product.prod_homepage = 1 if product.prod_homepage == None else None
    product.save()
    return HttpResponse(status=204) #retourne rien!!! <3

@superuser_required
def toggle_service_visibility(request, serv_id):
    service = get_object_or_404(Services, serv_id=serv_id)
    service.serv_visible = 1 if service.serv_visible == 0 else 0
    service.save()
    return HttpResponse(status=204) #retourne rien!!! <3

@superuser_required
def toggle_category_visibility(request, category_id):
    category = get_object_or_404(ProductsCategories, category_id=category_id)
    category.cat_visible = 1 if category.cat_visible == 0 else 0
    category.save()
    return HttpResponse(status=204) #retourne rien!!! <3

@superuser_required
def edit_product(request, prod_id=None):
    reviews = None  
    if prod_id is not None:
        product = get_object_or_404(Products, prod_id=prod_id)
        related_invoicedetails = InvoiceDetails.objects.filter(fk_product=prod_id)
        reviews = ProductsReviews.objects.filter(fk_product=prod_id) 
    else:
        product = None
        related_invoicedetails = None
    
    if request.method == 'POST':
        form = ProductForm(request.POST or None, request.FILES or None, instance=product)
        if request.FILES.get('fileinput_prod_image'):
            random_str = str(uuid.uuid4())
            filename = f'{random_str}_{request.FILES["fileinput_prod_image"].name}'
            filepath = 'media/img/products/'
            if product and (product.prod_image != "media/img/products/blank_product.png"):
                handle_remove_files(product.prod_image)
            handle_uploaded_files(request.FILES['fileinput_prod_image'], filename, filepath)
            product = form.save(commit=False)
            product.prod_image = f'{filepath}{filename}'
            product.save()
            return redirect('admin-products')
        else:
            form.save()
            return redirect('admin-products')
    else:
        new_reviewcount = 0
        if reviews:  
            new_reviewcount = reviews.filter(review_new=1).count()
        form = ProductForm(instance=product)
    
    return render(request, 'admin/edit_product.html', {'product': product, 'related_invoicedetails': related_invoicedetails, 'form': form, 'new_reviewcount': new_reviewcount})


@superuser_required
def permanent_remove_product(request, prod_id):
    product = get_object_or_404(Products, prod_id=prod_id)
    product.delete()
    if product and product.prod_image:
        handle_remove_files(product.prod_image)
    return redirect('admin-products') 

@superuser_required
def permanent_remove_category(request, category_id):
    category = get_object_or_404(ProductsCategories, category_id=category_id)
    category.delete()
    return redirect('admin-products')

@superuser_required
def edit_prod_review(request, fk_product):
    reviews = ProductsReviews.objects.filter(fk_product=fk_product)
    product = Products.objects.get(pk=fk_product)
    for review in reviews:
        review.review_new = None
        review.save()
    return render(request, 'admin/edit_prodreviews.html', {'reviews': reviews, 'product': product})

@superuser_required
def toggle_prodreview_visibility(request, review_id):
    review = get_object_or_404(ProductsReviews, review_id=review_id)
    review.review_visible = 1 if review.review_visible == None else None
    review.save()
    return HttpResponse(status=204) #retourne rien!!! <3



#SECTION REVIEWS
@superuser_required
def edit_serv_review(request, fk_service):
    reviews = ServicesReviews.objects.filter(fk_service=fk_service)
    service = Services.objects.get(pk=fk_service)
    for review in reviews:
        review.review_new = None
        review.save()
    return render(request, 'admin/edit_servreviews.html', {'reviews': reviews, 'service': service})


@superuser_required
def toggle_servreview_visibility(request, review_id):
    review = get_object_or_404(ServicesReviews, review_id=review_id)
    review.review_visible = 1 if review.review_visible == None else None
    review.save()
    return HttpResponse(status=204) #retourne rien!!! <3


# SECTION Promotions
@superuser_required
def promotions(request):
    promotions = Promotions.objects.all()
    now = datetime.date.today()
    return render(request, "admin/promotions.html", {'promotions': promotions, 'now': now})

@superuser_required
def edit_promotion(request, promo_id=None):
    if promo_id is not None:
        promotion = get_object_or_404(Promotions, promo_id=promo_id)
    else:
        promotion = None
    if request.method == 'POST':
        form = PromotionForm(request.POST or None, request.FILES or None, instance=promotion)
        if request.FILES.get('fileinput_promo_picture'):
            random_str = str(uuid.uuid4())
            filename = f'{random_str}_{request.FILES["fileinput_promo_picture"].name}'
            filepath = 'media/img/promotions/'
            if promotion and promotion.promo_picture:
                handle_remove_files(promotion.promo_picture)
            handle_uploaded_files(request.FILES['fileinput_promo_picture'], filename, filepath)
            promotion = form.save(commit=False)
            promotion.promo_picture = f'{filepath}{filename}'
            promotion.save()
            return redirect('admin-promotions')
        else:
            if form.is_valid():
                form.save()
            return redirect('admin-promotions')
    else:
        form = PromotionForm(instance=promotion)
    return render(request, 'admin/edit_promotion.html', {'promotion': promotion, 'form': form})

@superuser_required
def permanent_remove_promo(request, promo_id):
    promotion = get_object_or_404(Promotions, promo_id=promo_id)
    promotion.delete()
    return redirect('admin-promotions') 


# SECTION ACCOUNTS
@superuser_required
def reports(request):
    prodcat = ProductsCategories.objects.all()
    return render(request, "admin/reports.html", {'prodcat': prodcat})

@superuser_required
def print_salereports(request):
    error_message = None
    datestart = request.GET.get('salestart_date')
    dateend = request.GET.get('saleend_date')
    location = None
    if 'saleRadioOption' in request.GET:
        location = request.GET['saleRadioOption']
    if datestart and dateend:
        if location != 'all':
            invoices = Invoices.objects.filter(invoice_date__range=[datestart, dateend], invoice_location=location, invoice_status__in=['En attente de ramassage', 'Completé', 'En attente d\'expédition', 'Suspendu'])
        else:
            invoices = Invoices.objects.filter(invoice_date__range=[datestart, dateend], invoice_status__in=['En attente de ramassage', 'Completé', 'En attente d\'expédition', 'Suspendu'])
        infos = get_object_or_404(Infos, info_id=1)
        total = invoices.aggregate(Sum('invoice_total'))['invoice_total__sum']
        totaltps = invoices.aggregate(Sum('invoice_tps'))['invoice_tps__sum']
        totaltvq = invoices.aggregate(Sum('invoice_tvq'))['invoice_tvq__sum']
        payment_method_totals = invoices.values('fk_paymentmethod__paymet_name').annotate(total=Sum('invoice_total'))
        total_sanscartecadeau = invoices.exclude(fk_paymentmethod__paymet_name='Carte-Cadeau').aggregate(total=Sum('invoice_total'))['total']
        if 'print' in request.GET:
            printconfirmation = True
        elif 'view' in request.GET:
            printconfirmation = False
        return render(request, "admin/printform/print_salereport.html", {'invoices': invoices, 'infos': infos, 'total': total, 'totaltps' : totaltps, 'totaltvq' : totaltvq, 'payment_method_totals': payment_method_totals, 'total_sanscartecadeau': total_sanscartecadeau, 'printconfirmation': printconfirmation})
    return render(request, "admin/printform/print_salereport.html", {'error_message': error_message})


@superuser_required
def print_catreports(request):
    error_message = None
    catselect = request.GET.get('catreport_select')
    datestart = request.GET.get('catstart_date')
    dateend = request.GET.get('catend_date')
    if datestart and dateend and catselect:
        infos = get_object_or_404(Infos, info_id=1)
        if catselect == 'all':
            categories = ProductsCategories.objects.all()
            categories_sales = []
            for category in categories:
                products_category = category.products_set.all()
                sales_count = 0
                for product in products_category:
                    sales_count += InvoiceDetails.objects.filter(fk_product=product,fk_order__invoice_date__range=[datestart, dateend]).count()
                categories_sales.append({'category': category, 'sales_count': sales_count})
                if 'print' in request.GET:
                    printconfirmation = True
                elif 'view' in request.GET:
                    printconfirmation = False
            return render(request, "admin/printform/print_catreport.html", {'categories_sales': categories_sales, 'infos': infos, 'catselect': catselect, 'printconfirmation': printconfirmation})
        else:
            categorie = get_object_or_404(ProductsCategories, category_id=catselect)
            categories_sales = []
            products_category = categorie.products_set.all()
            for product in products_category:
                sales_count = InvoiceDetails.objects.filter(fk_product=product,fk_order__invoice_date__range=[datestart, dateend]).count()
                categories_sales.append({'product': product, 'sales_count': sales_count})
            if 'print' in request.GET:
                printconfirmation = True
            elif 'view' in request.GET:
                printconfirmation = False
            return render(request, "admin/printform/print_catreport.html", {'products_sales': categories_sales,'infos': infos,'catselect': catselect, 'printconfirmation': printconfirmation})
    return render(request, "admin/printform/print_catreport.html", {'error_message': error_message})

@superuser_required
def print_inventory(request):
    products = Products.objects.all().order_by('fk_company')
    infos = get_object_or_404(Infos, info_id=1)
    if 'print' in request.GET:
        printconfirmation = True
    elif 'view' in request.GET:
        printconfirmation = False
    return render(request, "admin/printform/print_inventory.html", {'infos': infos, 'products': products, 'printconfirmation': printconfirmation})


# SECTIONS ONLINE ORDERS
@superuser_required
def onlineorders(request):
    #'En attente de ramassage','Annulé','Completé','Suspendu','En attente d/'expédition'
    now = datetime.date.today()
    thirty_days_ago = now - datetime.timedelta(days=30)
    invoices = Invoices.objects.all()
    invoice_waiting_ship = Invoices.objects.filter(invoice_status='En attente d\'expédition')
    invoice_waiting_pickup = Invoices.objects.filter(invoice_status='En attente de ramassage')
    invoice_sent_past30days = Invoices.objects.filter(invoice_status='Completé', invoice_expe_date__range=[thirty_days_ago, now])
    invoicedetails = InvoiceDetails.objects.all()
    authuser = AuthUser.objects.all()
    paymentmethod = PaymentMethod.objects.all()
    return render(request, "admin/online_orders.html", {'invoices': invoices, 'invoicedetails' : invoicedetails, 'authuser' : authuser, 'paymentmethod' : paymentmethod, 'invoice_waiting_pickup': invoice_waiting_pickup, 'invoice_waiting_ship': invoice_waiting_ship, 'invoice_sent_past30days': invoice_sent_past30days})


# SECTION TREATMENTS
@superuser_required
def treatments(request):
    treatments = Treatments.objects.all()
    return render(request, "admin/treatments.html", {'treatments': treatments})


@superuser_required
def toggle_treatment_visibility(request, treat_id):
    treatment = get_object_or_404(Treatments, treat_id=treat_id)
    treatment.treat_visibility = 1 if treatment.treat_visibility == None else None
    treatment.save()
    return HttpResponse(status=204) #retourne rien!!! <3


@superuser_required
def edit_treatment(request, treat_id=None):
    if treat_id is not None:
        treatment = get_object_or_404(Treatments, treat_id=treat_id)
        treatment_plans = TreatmentsPlans.objects.filter(fk_treatment=treatment)
    else:
        treatment = None
        treatment_plans = None
    if request.method == 'POST':
        form = TreatmentForm(request.POST or None, request.FILES or None, instance=treatment)
        if request.FILES.get('fileinput_treat_image'):
            random_str = str(uuid.uuid4())
            filename = f'{random_str}_{request.FILES["fileinput_treat_image"].name}'
            filepath = 'media/img/treatments/'
            if treatment and treatment.treat_image:
                handle_remove_files(treatment.treat_image)
            handle_uploaded_files(request.FILES['fileinput_treat_image'], filename, filepath)
            treatment = form.save(commit=False)
            treatment.treat_image = f'{filepath}{filename}'
            treatment.save()
            return redirect('admin-treatments')
        else:
            if form.is_valid():
                form.save()
            return redirect('admin-treatments')
    else:
        form = TreatmentForm(instance=treatment)
    return render(request, 'admin/edit_treatments.html', {'treatment': treatment, 'form': form, 'treatmentsplans': treatment_plans})


@superuser_required
def edit_treatmentplan(request, fk_plan):
    treatmentplan = get_object_or_404(TreatmentsPlans, treatplan_id=fk_plan)
    return render(request, "admin/edit_treatmentsplans.html", {'treatmentplan': treatmentplan})

@superuser_required
def add_treatmentplan(request, fk_treatment):
    if request.method == 'POST':
        form = TreatmentPlanForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('edit_treatment', treat_id=fk_treatment)
    else:
        form = TreatmentPlanForm(initial={'fk_treatment': fk_treatment}) 
    return render(request, 'admin/add_treatmentplan.html', {'form': form, 'fk_treatment': fk_treatment})

@superuser_required
def permanent_remove_treatment(request, treat_id):
    treatment = get_object_or_404(Treatments, treat_id=treat_id)
    TreatmentsOptions.objects.filter(fk_plan__fk_treatment=treat_id).delete()
    TreatmentsPlans.objects.filter(fk_treatment=treatment).delete()
    treatment.delete()
    return redirect('admin-treatments')

@superuser_required
def permanent_remove_treatplan(request, treatplan_id):
    treatmentplan = get_object_or_404(TreatmentsPlans, treatplan_id=treatplan_id)
    TreatmentsOptions.objects.filter(fk_plan=treatmentplan).delete()
    treatmentplan.delete()
    return HttpResponse(status=204) 

@superuser_required
def permanent_remove_treatopt(request, treatopt_id):
    treatmentopt = get_object_or_404(TreatmentsOptions, treatopt_id=treatopt_id)
    treatmentopt.delete()
    return HttpResponse(status=204) 


@superuser_required
def add_treatmentopt(request, fk_plan):
    if request.method == 'POST':
        form = TreatmentOptForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('edit_treatmentplan', fk_plan=fk_plan)
    else:
        form = TreatmentOptForm(initial={'fk_plan': fk_plan}) 
    return render(request, 'admin/edit_treatmentoption.html', {'form': form, 'fk_plan': fk_plan})




################# JSON ################# JSON ################# JSON ################# JSON ################# JSON ################# JSON ################# JSON ################# JSON ################# JSON #################
@superuser_required
def getProducts(request):
    products = Products.objects.all().order_by('prod_name').values('prod_id', 'prod_name', 'prod_description', 'prod_image', 'prod_price', 'prod_stock', 'prod_visible', 'fk_category__cat_name', 'fk_company__sup_companyname', 'prod_homepage')
    num_products_on_homepage = Products.objects.filter(prod_homepage=1).count()
    return JsonResponse({"products": list(products), "num_products_on_homepage": num_products_on_homepage})

@superuser_required
def getProdReviews(request, fk_product):
    reviews = ProductsReviews.objects.order_by('review_date').filter(fk_product=fk_product).values('review_id', 'fk_product__prod_name', 'fk_user__first_name', 'review_message', 'review_rating', 'review_date', 'review_visible', 'review_new')
    return JsonResponse({"reviews": list(reviews)})

@superuser_required
def getCategories(request):
    prodcategory = ProductsCategories.objects.all()
    return JsonResponse({"prodcategory": list(prodcategory.values())})

@superuser_required
def getServices(request):
    services = Services.objects.all()
    return JsonResponse({"services": list(services.values())})

@superuser_required
def getSuppliers(request):
    suppliers = Suppliers.objects.annotate(nbr_products=Count('products')).values('sup_id', 'sup_companyname', 'sup_email', 'sup_phone', 'sup_website', 'sup_contactname', 'sup_visible', 'nbr_products')
    return JsonResponse({"suppliers": list(suppliers)})

@superuser_required
def getServReviews(request, fk_service):
    reviews = ServicesReviews.objects.order_by('review_date').filter(fk_service=fk_service).values('review_id', 'fk_service__serv_name', 'fk_user__first_name', 'review_message', 'review_rating', 'review_date', 'review_visible', 'review_new')
    return JsonResponse({"reviews": list(reviews)})

@superuser_required
def getTreatments(request):
    treatments = Treatments.objects.all()
    return JsonResponse({"treatments": list(treatments.values())})

@superuser_required
def getTreatmentsPlan(request, fk_treatment):
    treatmentplan = TreatmentsPlans.objects.filter(fk_treatment=fk_treatment).values('treatplan_id', 'treatplan_name', 'treatplan_description', 'treatplan_efficacity', 'treatplan_price')
    return JsonResponse({"treatmentplans": list(treatmentplan)})

@superuser_required
def getTreatmentsOption(request, fk_plan):
    treatmentopts = TreatmentsOptions.objects.filter(fk_plan=fk_plan).values('treatopt_id', 'treatopt_name', 'treatopt_description', 'fk_plan__treatplan_id', 'fk_plan__fk_treatment')
    return JsonResponse({"treatmentopts": list(treatmentopts)})

@superuser_required
def getHomeImg(request):
    homeimgs = InfosImgAcceuil.objects.all()
    return JsonResponse({"homeimgs": list(homeimgs.values())})

@superuser_required
def getAchievementsImg(request, fk_service):
    achievements = Achievements.objects.filter(fk_service=fk_service)
    return JsonResponse({"achievements": list(achievements.values())})

@superuser_required
def getOnlineOrders(request, area):
    onlineorders = Invoices.objects.filter(invoice_status=area).values('invoice_id', 'invoice_date', 'fk_user__first_name', 'fk_user__last_name', 'invoice_status', 'invoice_delivery_address', 'invoice_total')
    return JsonResponse({"onlineorders": list(onlineorders)})


def getPromotionsImages(request):
    image_dir = os.path.join(settings.MEDIA_ROOT, 'img', 'promotions')
    files = os.listdir(image_dir)
    image_urls = [request.build_absolute_uri(os.path.join(settings.MEDIA_URL, 'img', 'promotions', filename)) for filename in files]
    return JsonResponse({'image_urls': image_urls})



# Cest la section qui handle les uploads
def handle_uploaded_files(file, filename, path):
    if file:
        path = os.path.join(path, filename)

        with open(path, 'wb+') as destination:
            for chunk in file.chunks():
                destination.write(chunk)


# Cest la section qui handle les file remove
def handle_remove_files(path):
    try:
        path = os.remove(path)
    except Exception as e:
        print(f"Error removing file {path}: {e}") #Doit trouver une meilleur solution que sa mais au moin sa catch!


# SEULEMENT UTILISER DANS LES PHOTOS EMPLOYEE
def handle_uploaded_file(file, folder_path):
    os.makedirs(folder_path, exist_ok=True)
    random_filename = str(uuid.uuid4())

    with open(os.path.join(folder_path, random_filename + file.name), 'wb+') as destination:
        for chunk in file.chunks():
            destination.write(chunk)

    return random_filename
            
def upload_files(request, id):
    try:
        employee = AuthUser.objects.get(id=id)
        if request.method == 'POST':
            form = FileUploadForm(request.POST, request.FILES)
            if form.is_valid():
                user_folder_path = f"media/img/pictures/{id}/"
                file = request.FILES['file1']
                handle_uploaded_file(file, user_folder_path)

                return redirect('edit_employee', id=id)
        else:
            form = FileUploadForm()
    except AuthUser.DoesNotExist:
        raise Http404("Employee does not exist")
    return render(request, 'admin/upload_files.html', {'form': form, 'selected_user': employee})