from django.db import models

class Products(models.Model):
    prod_id = models.AutoField(primary_key=True)
    prod_name = models.CharField(max_length=150)
    fk_company = models.ForeignKey('Suppliers', models.DO_NOTHING, db_column='fk_company')
    fk_category = models.ForeignKey('ProductsCategories', models.DO_NOTHING, db_column='fk_category')
    prod_description = models.CharField(max_length=2500)
    prod_image = models.CharField(max_length=1500, blank=True, null=True)
    prod_price = models.FloatField()
    prod_size = models.CharField(max_length=25, blank=True, null=True)
    prod_stock = models.IntegerField()
    prod_visible = models.IntegerField()
    prod_creationdate = models.DateTimeField(blank=True, null=True)
    prod_enddate = models.DateTimeField(blank=True, null=True)
    prod_homepage = models.IntegerField(blank=True, null=True)
    prod_deleted = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'products'

class ProductsCategories(models.Model):
    category_id = models.AutoField(primary_key=True)
    cat_name = models.CharField(max_length=150)
    cat_desc = models.CharField(max_length=1500, blank=True, null=True)
    cat_visible = models.IntegerField()

    class Meta:
        managed = False
        db_table = 'products_categories'

class Suppliers(models.Model):
    sup_id = models.AutoField(primary_key=True)
    sup_companyname = models.CharField(max_length=200)
    sup_email = models.CharField(max_length=150, blank=True, null=True)
    sup_phone = models.CharField(max_length=12, blank=True, null=True)
    sup_website = models.CharField(max_length=250, blank=True, null=True)
    sup_contactname = models.CharField(max_length=150, blank=True, null=True)
    sup_visible = models.IntegerField(blank=True, null=True)
    sup_deleted = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'suppliers'

class Services(models.Model):
    serv_id = models.AutoField(primary_key=True)
    serv_name = models.CharField(max_length=20)
    serv_price = models.FloatField()
    serv_description = models.CharField(max_length=141)
    serv_homepage = models.IntegerField(blank=True, null=True)
    serv_visible = models.IntegerField(default=1)

    class Meta:
        managed = False
        db_table = 'services'

class Treatments(models.Model):
    treat = models.OneToOneField('TreatmentsPlans', models.DO_NOTHING, primary_key=True)
    treat_name = models.CharField(max_length=150)
    treat_description = models.CharField(max_length=500, blank=True, null=True)
    treat_image = models.CharField(max_length=5000, blank=True, null=True)
    treat_visibility = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'treatments'


class TreatmentsOptions(models.Model):
    treatopt_id = models.AutoField(primary_key=True)
    fk_plan = models.ForeignKey('TreatmentsPlans', models.DO_NOTHING, db_column='fk_plan')
    treatopt_name = models.CharField(max_length=40)
    treatopt_description = models.CharField(max_length=75, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'treatments_options'


class TreatmentsPlans(models.Model):
    treatplan_id = models.AutoField(primary_key=True)
    treatplan_name = models.CharField(max_length=150)
    treatplan_description = models.CharField(max_length=500, blank=True, null=True)
    treatplan_efficacity = models.IntegerField(db_comment='efficacitee de 1 a 5')
    treatplan_price = models.IntegerField()
    fk_treatment = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'treatments_plans'

class AuthUser(models.Model):
    password = models.CharField(max_length=128)
    last_login = models.DateTimeField(blank=True, null=True)
    is_superuser = models.IntegerField()
    username = models.CharField(unique=True, max_length=150)
    first_name = models.CharField(max_length=150)
    last_name = models.CharField(max_length=150)
    email = models.CharField(max_length=254, blank=True, null=True)
    is_staff = models.IntegerField()
    is_active = models.IntegerField()
    date_joined = models.DateTimeField()
    phone = models.CharField(max_length=12, blank=True, null=True)
    address = models.CharField(max_length=200, blank=True, null=True)
    region = models.CharField(max_length=6)
    country = models.CharField(max_length=6)
    city = models.CharField(max_length=50, blank=True, null=True)
    postal_code = models.CharField(max_length=7, blank=True, null=True)
    picture = models.CharField(max_length=250, blank=True, null=True)
    lastminuteoffer = models.IntegerField(default=0)
    newpromo = models.IntegerField(default=0)
    title = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'auth_user'

class ServicesReviews(models.Model):
    review_id = models.AutoField(primary_key=True)
    fk_service = models.ForeignKey(Services, models.DO_NOTHING, db_column='fk_service')
    fk_user = models.ForeignKey(AuthUser, models.DO_NOTHING, db_column='fk_user')
    review_message = models.CharField(max_length=500)
    review_rating = models.IntegerField()
    review_date = models.DateTimeField(blank=True, null=True)
    review_visible = models.IntegerField(blank=True, null=True)
    review_new = models.IntegerField(default=1)

    class Meta:
        managed = False
        db_table = 'services_reviews'

class Faq(models.Model):
    faq_question = models.CharField(max_length=100)
    faq_answer = models.CharField(max_length=500)

    class Meta:
        managed = False
        db_table = 'faq'

class Achievements(models.Model):
    fk_service = models.ForeignKey('Services', models.DO_NOTHING, db_column='fk_service')
    achiev_image = models.CharField(max_length=500)

    class Meta:
        managed = False
        db_table = 'achievements'

class ServicesByEmp(models.Model):
    fk_user = models.ForeignKey(AuthUser, models.DO_NOTHING, db_column='fk_user')
    fk_service = models.ForeignKey(Services, models.DO_NOTHING, db_column='fk_service')

    class Meta:
        managed = False
        db_table = 'services_by_emp'

class Credits(models.Model):
    credit_id = models.AutoField(primary_key=True)
    fk_invoice = models.ForeignKey('Invoices', models.DO_NOTHING, db_column='fk_invoice', blank=True, null=True)
    fk_user = models.ForeignKey(AuthUser, models.DO_NOTHING, db_column='fk_user')
    credit_event = models.IntegerField()
    credit_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = False
        db_table = 'credits'

class InvoiceDetails(models.Model):
    invdet_id = models.AutoField(primary_key=True)
    invdet_other = models.CharField(max_length=50, blank=True, null=True)
    fk_order = models.ForeignKey('Invoices', models.DO_NOTHING, db_column='fk_order')
    fk_product = models.ForeignKey('Products', models.DO_NOTHING, db_column='fk_product', blank=True, null=True)
    fk_service = models.ForeignKey('Services', models.DO_NOTHING, db_column='fk_service', blank=True, null=True)
    fk_promo = models.ForeignKey('Promotions', models.DO_NOTHING, db_column='fk_promo', blank=True, null=True)
    invdet_quantity = models.FloatField()
    invdet_unitprice = models.FloatField()

    class Meta:
        managed = False
        db_table = 'invoice_details'

class Invoices(models.Model):
    invoice_id = models.AutoField(primary_key=True)
    fk_user = models.ForeignKey(AuthUser, models.DO_NOTHING, db_column='fk_user')
    invoice_date = models.DateTimeField(auto_now_add=True)
    invoice_delivery_address = models.CharField(max_length=250, blank=True, null=True)
    invoice_total = models.FloatField()
    invoice_tps = models.FloatField()
    invoice_tvq = models.FloatField()
    invoice_discount = models.IntegerField(blank=True, null=True)
    invoice_status = models.CharField(max_length=23)
    invoice_location = models.CharField(max_length=15)
    fk_paymentmethod = models.ForeignKey('PaymentMethod', models.DO_NOTHING, db_column='fk_paymentmethod')
    fk_emp = models.ForeignKey(AuthUser, models.DO_NOTHING, db_column='fk_emp', related_name='invoices_fk_emp_set', blank=True, null=True)
    invoice_expe_date = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'invoices'

class PaymentMethod(models.Model):
    paymet_id = models.AutoField(primary_key=True)
    paymet_name = models.CharField(max_length=16)

    class Meta:
        managed = False
        db_table = 'payment_method'

class Infos(models.Model):
    info_id = models.AutoField(primary_key=True)
    info_name = models.CharField(max_length=150)
    info_description = models.CharField(max_length=150)
    info_responsable_donnees = models.CharField(max_length=100, blank=True, null=True)
    info_responsable_donnees_courriel = models.CharField(max_length=100, blank=True, null=True)
    info_adress = models.CharField(max_length=150)
    info_city = models.CharField(max_length=100)
    info_region = models.CharField(max_length=100)
    info_country = models.CharField(max_length=100)
    info_postal_code = models.CharField(max_length=7)
    info_phone = models.CharField(max_length=12)
    info_email = models.CharField(max_length=150)
    info_img_menu = models.CharField(max_length=5000, blank=True, null=True)
    info_img_favicon = models.CharField(max_length=5000, blank=True, null=True)
    info_img_rapport = models.CharField(max_length=5000, blank=True, null=True)
    info_img_accueil = models.CharField(max_length=5000, blank=True, null=True)
    info_tps = models.FloatField()
    info_tvq = models.FloatField()
    info_invoicemsg = models.CharField(max_length=100, blank=True, null=True)
    info_numerocommerce = models.CharField(max_length=50, blank=True, null=True)
    info_politique = models.TextField(blank=True, null=True)
    info_aboutus = models.TextField(blank=True, null=True)
    info_slogan = models.CharField(max_length=100, blank=True, null=True)
    info_credits_ponderation = models.FloatField()

    class Meta:
        managed = False
        db_table = 'infos'

class Promotions(models.Model):
    promo_id = models.AutoField(primary_key=True)
    promo_name = models.CharField(max_length=150)
    promo_code = models.CharField(max_length=8)
    promo_title = models.CharField(max_length=150)
    promo_description = models.CharField(max_length=1500, blank=True, null=True)
    promo_discount = models.IntegerField()
    fk_company = models.ForeignKey('Suppliers', models.DO_NOTHING, db_column='fk_company', blank=True, null=True)
    fk_category = models.ForeignKey(ProductsCategories, models.DO_NOTHING, db_column='fk_category', blank=True, null=True)
    promo_datestart = models.DateField()
    promo_dateend = models.DateField()
    promo_picture = models.CharField(max_length=1500)

    class Meta:
        managed = False
        db_table = 'promotions'

class InfosImgAcceuil(models.Model):
    img_id = models.AutoField(primary_key=True)
    img_path = models.CharField(max_length=5000)

    class Meta:
        managed = False
        db_table = 'infos_img_acceuil'

class Cart(models.Model):
    cart_id = models.AutoField(primary_key=True)
    fk_user = models.ForeignKey(AuthUser, models.DO_NOTHING, db_column='fk_user', blank=True, null=True)
    fk_product = models.ForeignKey('Products', models.DO_NOTHING, db_column='fk_product', blank=True, null=True)
    fk_promo = models.ForeignKey('Promotions', models.DO_NOTHING, db_column='fk_promo', blank=True, null=True)
    cart_quantity = models.IntegerField(blank=True, null=True)
    cart_unitprice = models.FloatField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'cart'

class ProductsReviews(models.Model):
    review_id = models.AutoField(primary_key=True)
    fk_product = models.ForeignKey(Products, models.DO_NOTHING, db_column='fk_product')
    fk_user = models.ForeignKey(AuthUser, models.DO_NOTHING, db_column='fk_user')
    review_date = models.DateTimeField(blank=True, null=True)
    review_rating = models.IntegerField()
    review_message = models.CharField(max_length=500)
    review_visible = models.IntegerField(blank=True, null=True)
    review_new = models.IntegerField(default=1)

    class Meta:
        managed = False
        db_table = 'products_reviews'

class Giftcards(models.Model):
    giftcard_id = models.AutoField(primary_key=True)
    gift_code = models.CharField(max_length=450)
    gift_initial_value = models.FloatField()
    gift_creationdate = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'giftcards'