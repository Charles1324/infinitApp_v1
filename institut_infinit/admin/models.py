# This is an auto-generated Django model module.
# You'll have to do the following manually to clean this up:
#   * Rearrange models' order
#   * Make sure each model has one field with primary_key=True
#   * Make sure each ForeignKey and OneToOneField has `on_delete` set to the desired behavior
#   * Remove `managed = False` lines if you wish to allow Django to create, modify, and delete the table
# Feel free to rename the models, but don't rename db_table values or field names.
from django.db import models


class Achievements(models.Model):
    fk_service = models.ForeignKey('Services', models.DO_NOTHING, db_column='fk_service')
    achiev_image = models.CharField(max_length=500)

    class Meta:
        managed = False
        db_table = 'achievements'


class AuthGroup(models.Model):
    name = models.CharField(unique=True, max_length=150)

    class Meta:
        managed = False
        db_table = 'auth_group'


class AuthGroupPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)
    permission = models.ForeignKey('AuthPermission', models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_group_permissions'
        unique_together = (('group', 'permission'),)


class AuthPermission(models.Model):
    name = models.CharField(max_length=255)
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING)
    codename = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'auth_permission'
        unique_together = (('content_type', 'codename'),)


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
    contactmode = models.CharField(max_length=15)
    picture = models.CharField(max_length=250, blank=True, null=True)
    rappelrdv = models.IntegerField()
    lastminuteoffer = models.IntegerField()
    newpromo = models.IntegerField()
    deleted_user = models.IntegerField(blank=True, null=True)
    title = models.CharField(max_length=50, blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'auth_user'


class AuthUserGroups(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    group = models.ForeignKey(AuthGroup, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_groups'
        unique_together = (('user', 'group'),)


class AuthUserUserPermissions(models.Model):
    id = models.BigAutoField(primary_key=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)
    permission = models.ForeignKey(AuthPermission, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'auth_user_user_permissions'
        unique_together = (('user', 'permission'),)


class Calendar(models.Model):
    id = models.AutoField(db_column='ID', primary_key=True)  # Field name made lowercase.
    eventname = models.CharField(db_column='EventName', max_length=255, blank=True, null=True)  # Field name made lowercase.
    starttime = models.DateTimeField(db_column='StartTime', blank=True, null=True)  # Field name made lowercase.
    endtime = models.DateTimeField(db_column='EndTime', blank=True, null=True)  # Field name made lowercase.
    location = models.CharField(db_column='Location', max_length=255, blank=True, null=True)  # Field name made lowercase.
    description = models.TextField(db_column='Description', blank=True, null=True)  # Field name made lowercase.
    fk_employee = models.ForeignKey(AuthUser, models.DO_NOTHING, db_column='fk_employee', blank=True, null=True)
    fk_user = models.ForeignKey(AuthUser, models.DO_NOTHING, db_column='fk_user', related_name='calendar_fk_user_set', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'calendar'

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


class Credits(models.Model):
    credit_id = models.AutoField(primary_key=True)
    fk_invoice = models.ForeignKey('Invoices', models.DO_NOTHING, db_column='fk_invoice', blank=True, null=True)
    fk_user = models.ForeignKey(AuthUser, models.DO_NOTHING, db_column='fk_user')
    credit_event = models.IntegerField()
    credit_date = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = False
        db_table = 'credits'


class DjangoAdminLog(models.Model):
    action_time = models.DateTimeField()
    object_id = models.TextField(blank=True, null=True)
    object_repr = models.CharField(max_length=200)
    action_flag = models.PositiveSmallIntegerField()
    change_message = models.TextField()
    content_type = models.ForeignKey('DjangoContentType', models.DO_NOTHING, blank=True, null=True)
    user = models.ForeignKey(AuthUser, models.DO_NOTHING)

    class Meta:
        managed = False
        db_table = 'django_admin_log'


class DjangoContentType(models.Model):
    app_label = models.CharField(max_length=100)
    model = models.CharField(max_length=100)

    class Meta:
        managed = False
        db_table = 'django_content_type'
        unique_together = (('app_label', 'model'),)


class DjangoMigrations(models.Model):
    id = models.BigAutoField(primary_key=True)
    app = models.CharField(max_length=255)
    name = models.CharField(max_length=255)
    applied = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_migrations'


class DjangoSession(models.Model):
    session_key = models.CharField(primary_key=True, max_length=40)
    session_data = models.TextField()
    expire_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'django_session'


class Faq(models.Model):
    faq_question = models.CharField(max_length=100)
    faq_answer = models.CharField(max_length=500)

    class Meta:
        managed = False
        db_table = 'faq'


class Giftcards(models.Model):
    giftcard_id = models.AutoField(primary_key=True)
    gift_code = models.CharField(max_length=450)
    gift_initial_value = models.FloatField()
    gift_creationdate = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = False
        db_table = 'giftcards'


class GiftcardsTransactions(models.Model):
    giftt_id = models.AutoField(primary_key=True)
    fk_giftcard = models.ForeignKey(Giftcards, models.DO_NOTHING, db_column='fk_giftcard')
    fk_invoice = models.ForeignKey('Invoices', models.DO_NOTHING, db_column='fk_invoice')
    giftt_event = models.FloatField()

    class Meta:
        managed = False
        db_table = 'giftcards_transactions'


class Infos(models.Model):
    info_id = models.AutoField(primary_key=True)
    info_name = models.CharField(max_length=150)
    info_description = models.CharField(max_length=150)
    info_responsable_donnees = models.CharField(max_length=100)
    info_responsable_donnees_courriel = models.CharField(max_length=100)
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
    info_invoicemsg = models.CharField(max_length=100, null=True)
    info_numerocommerce = models.CharField(max_length=50, null=True)
    info_politique = models.TextField(null=True)
    info_aboutus = models.TextField(null=True)
    info_slogan = models.TextField(max_length=100, null=True)
    info_credits_ponderation = models.FloatField()

    class Meta:
        managed = False
        db_table = 'infos'


class InvoiceDetails(models.Model):
    invdet_id = models.AutoField(primary_key=True)
    invdet_other = models.CharField(max_length=50, blank=True, null=True)
    fk_order = models.ForeignKey('Invoices', models.DO_NOTHING, db_column='fk_order')
    fk_product = models.ForeignKey('Products', models.DO_NOTHING, db_column='fk_product', blank=True, null=True)
    fk_service = models.ForeignKey('Services', models.DO_NOTHING, db_column='fk_service', blank=True, null=True)
    fk_promo = models.ForeignKey('Promotions', models.DO_NOTHING, db_column='fk_promo', blank=True, null=True)
    invdet_quantity = models.FloatField()
    invdet_unitprice = models.FloatField()

    def row_total(self):
        return self.invdet_quantity * self.invdet_unitprice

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
    invoice_expe_date = models.DateTimeField()

    class Meta:
        managed = False
        db_table = 'invoices'


class PaymentMethod(models.Model):
    paymet_id = models.AutoField(primary_key=True)
    paymet_name = models.CharField(max_length=16)

    class Meta:
        managed = False
        db_table = 'payment_method'


class Products(models.Model):
    prod_id = models.AutoField(primary_key=True)
    prod_name = models.CharField(max_length=150)
    fk_company = models.ForeignKey('Suppliers', models.DO_NOTHING, db_column='fk_company')
    fk_category = models.ForeignKey('ProductsCategories', models.DO_NOTHING, db_column='fk_category', blank=True, null=True)
    prod_description = models.CharField(max_length=2500)
    prod_image = models.CharField(max_length=1500, blank=True, null=True, default="static/media/img/products/blank_product.png")
    prod_price = models.FloatField()
    prod_size = models.CharField(max_length=25, blank=True, null=True)
    prod_stock = models.IntegerField()
    prod_visible = models.IntegerField(default=1)
    prod_creationdate = models.DateTimeField(auto_now_add=True)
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
    cat_visible = models.IntegerField(blank=True, null=True, default=1)
    
    def __str__(self):
        return self.cat_name

    class Meta:
        managed = False
        db_table = 'products_categories'


class ProductsReviews(models.Model):
    review_id = models.AutoField(primary_key=True)
    fk_product = models.ForeignKey(Products, models.DO_NOTHING, db_column='fk_product')
    fk_user = models.ForeignKey(AuthUser, models.DO_NOTHING, db_column='fk_user')
    review_rating = models.IntegerField()
    review_message = models.CharField(max_length=500)
    review_date = models.DateTimeField(auto_now_add=True)
    review_visible = models.IntegerField(default=None)
    review_new = models.IntegerField(default=1)

    class Meta:
        managed = False
        db_table = 'products_reviews'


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
    promo_homepage = models.IntegerField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'promotions'


class Services(models.Model):
    serv_id = models.AutoField(primary_key=True)
    serv_name = models.CharField(max_length=20)
    serv_price = models.FloatField()
    serv_description = models.CharField(max_length=141)
    serv_image = models.CharField(max_length=1500, blank=True, null=True)
    serv_homepage = models.IntegerField(blank=True, null=True)
    serv_visible = models.IntegerField(default=1)

    def __str__(self):
        return self.serv_name

    class Meta:
        managed = False
        db_table = 'services'


class ServicesByEmp(models.Model):
    fk_user = models.ForeignKey(AuthUser, models.DO_NOTHING, db_column='fk_user')
    fk_service = models.ForeignKey(Services, models.DO_NOTHING, db_column='fk_service')

    class Meta:
        managed = False
        db_table = 'services_by_emp'


class ServicesReviews(models.Model):
    review_id = models.AutoField(primary_key=True)
    fk_service = models.ForeignKey(Services, models.DO_NOTHING, db_column='fk_service')
    fk_user = models.ForeignKey(AuthUser, models.DO_NOTHING, db_column='fk_user')
    review_message = models.CharField(max_length=500)
    review_rating = models.IntegerField()
    review_date = models.DateTimeField(auto_now_add=True)
    review_visible = models.IntegerField(default=None)
    review_new = models.IntegerField(default=1)
    class Meta:
        managed = False
        db_table = 'services_reviews'


class Suppliers(models.Model):
    sup_id = models.AutoField(primary_key=True)
    sup_companyname = models.CharField(max_length=200)
    sup_email = models.CharField(max_length=150, blank=True, null=True)
    sup_phone = models.CharField(max_length=12, blank=True, null=True)
    sup_website = models.CharField(max_length=250, blank=True, null=True)
    sup_contactname = models.CharField(max_length=150, blank=True, null=True)
    sup_visible = models.IntegerField(blank=True, null=True)
    sup_deleted = models.IntegerField(default=None)

    def __str__(self):
        return self.sup_companyname

    class Meta:
        managed = False
        db_table = 'suppliers'


class Treatments(models.Model):
    treat_id = models.AutoField(primary_key=True)
    treat_name = models.CharField(max_length=150)
    treat_description = models.CharField(max_length=500, blank=True, null=True)
    treat_image = models.CharField(max_length=5000, blank=True, null=True)
    treat_visibility = models.IntegerField(blank=True, null=True, default=1)

    class Meta:
        managed = False
        db_table = 'treatments'

    def __str__(self):
        return self.treat_name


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
    treatplan_price = models.FloatField()
    fk_treatment = models.ForeignKey(Treatments, models.DO_NOTHING, db_column='fk_treatment', blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'treatments_plans'

    def __str__(self):
        return self.treatplan_name
    
class InfosImgAcceuil(models.Model):
    img_id = models.AutoField(primary_key=True)
    img_path = models.CharField(max_length=5000)

    class Meta:
        managed = False
        db_table = 'infos_img_acceuil'


class ProductsNotifications(models.Model):
    fk_product = models.IntegerField()
    fk_user = models.IntegerField()
    prodnotif_sentdate = models.DateTimeField(blank=True, null=True)

    class Meta:
        managed = False
        db_table = 'products_notifications'
