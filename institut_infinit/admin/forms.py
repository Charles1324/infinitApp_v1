from django import forms
from .models import *
from django.contrib.auth.forms import PasswordChangeForm


class InfosForm(forms.ModelForm):
    class Meta:
        model = Infos
        fields = ['info_name', 'info_description', 'info_adress', 'info_city', 'info_region', 'info_country', 'info_postal_code', 'info_phone', 'info_img_menu', 'info_img_favicon', 'info_img_rapport', 'info_tps', 'info_tvq', 'info_invoicemsg', 'info_numerocommerce', 'info_slogan', 'info_responsable_donnees', 'info_responsable_donnees_courriel', 'info_credits_ponderation', 'info_pin']
        widgets = {
            'info_name': forms.TextInput(attrs={'class': 'form-control' }),
            'info_description': forms.TextInput(attrs={'class': 'form-control'}),
            'info_adress': forms.TextInput(attrs={'class': 'form-control'}),
            'info_responsable_donnees': forms.TextInput(attrs={'class': 'form-control'}),
            'info_responsable_donnees_courriel': forms.EmailInput(attrs={'class': 'form-control'}),
            'info_city': forms.TextInput(attrs={'class': 'form-control'}),
            'info_region': forms.TextInput(attrs={'class': 'form-control'}),
            'info_country': forms.TextInput(attrs={'class': 'form-control'}),
            'info_postal_code': forms.TextInput(attrs={'class': 'form-control', 'pattern': '[A-Z][0-9][A-Z] [0-9][A-Z][0-9]'}),
            'info_phone': forms.TextInput(attrs={'class': 'form-control', 'pattern': '[0-9]{3} [0-9]{3}-[0-9]{4}'}),
            'info_tps': forms.TextInput(attrs={'class': 'form-control'}),
            'info_tvq': forms.TextInput(attrs={'class': 'form-control'}), 
            'info_img_menu': forms.TextInput(attrs={'class': 'form-control'}),
            'info_img_favicon': forms.TextInput(attrs={'class': 'form-control'}),
            'info_img_rapport': forms.TextInput(attrs={'class': 'form-control'}),  
            'info_img_accueil': forms.TextInput(attrs={'class': 'form-control'}),  
            'info_invoicemsg': forms.TextInput(attrs={'class': 'form-control'}),             
            'info_numerocommerce': forms.TextInput(attrs={'class': 'form-control'}),
            'info_slogan': forms.TextInput(attrs={'class': 'form-control'}),    
            'info_credits_ponderation': forms.NumberInput(attrs={'class': 'form-control'}),      
            'info_pin': forms.NumberInput(attrs={'class': 'form-control', 'type': 'password', 'maxlength': '4' , 'minlength': '4'}), 
        }

class PolitiqueForm(forms.ModelForm):
    class Meta:
        model = Infos
        fields = ['info_politique']
        widgets = {
            'info_politique': forms.Textarea(attrs={'class': 'form-control' }),       
        }

class TreatmentForm(forms.ModelForm):
    class Meta:
        model = Treatments
        fields = ['treat_name', 'treat_description', 'treat_image']
        widgets = {
            'treat_name': forms.Textarea(attrs={'class': 'form-control' }), 
            'treat_description': forms.Textarea(attrs={'class': 'form-control'}),
            'treat_image': forms.TextInput(attrs={'class': 'form-control'}),      
        }

class TreatmentPlanForm(forms.ModelForm):
    class Meta:
        model = TreatmentsPlans
        fields = ['treatplan_name', 'treatplan_description', 'treatplan_efficacity', 'treatplan_price', 'fk_treatment']
        widgets = {  
            'treatplan_name': forms.Textarea(attrs={'class': 'form-control' }),
            'treatplan_description': forms.Textarea(attrs={'class': 'form-control'}),     
            'treatplan_efficacity': forms.NumberInput(attrs={'class': 'form-control', 'max': '5', 'min': '1'}),   
            'treatplan_price': forms.NumberInput(attrs={'class': 'form-control'}),
            'fk_treatment': forms.Select(attrs={'class': 'form-control' }),   
        }

class TreatmentOptForm(forms.ModelForm):
    class Meta:
        model = TreatmentsOptions
        fields = ['fk_plan', 'treatopt_name', 'treatopt_description']
        widgets = {
            'fk_plan': forms.Select(attrs={'class': 'form-control' }),  
            'treatopt_name': forms.TextInput(attrs={'class': 'form-control'}),     
            'treatopt_description': forms.TextInput(attrs={'class': 'form-control'}),    
        }

class AboutusForm(forms.ModelForm):
    class Meta:
        model = Infos
        fields = ['info_aboutus']
        widgets = {
            'info_aboutus': forms.Textarea(attrs={'class': 'form-control' }),       
        }

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = AuthUser
        fields = ['first_name', 'last_name', 'email', 'phone', 'address', 'region', 'country', 'city', 'postal_code', 'picture', 'title']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
            'address': forms.TextInput(attrs={'class': 'form-control'}),
            'region': forms.TextInput(attrs={'class': 'form-control'}),
            'country': forms.TextInput(attrs={'class': 'form-control'}),
            'city': forms.TextInput(attrs={'class': 'form-control'}),
            'postal_code': forms.TextInput(attrs={'class': 'form-control'}),
            'picture': forms.TextInput(attrs={'class': 'form-control'}),
            'title': forms.TextInput(attrs={'class': 'form-control'}),
        }


class ProductForm(forms.ModelForm):
    class Meta:
        model = Products
        fields = ['prod_name', 'fk_category', 'fk_company', 'prod_stock', 'prod_description', 'prod_price', 'prod_size', 'prod_enddate', 'prod_deleted', 'prod_image']
        widgets = {
            'prod_name': forms.TextInput(attrs={'class': 'form-control'}),
            'fk_company': forms.Select(attrs={'class': 'form-control'}),
            'fk_category': forms.Select(attrs={'class': 'form-control'}),
            'prod_description': forms.Textarea(attrs={'class': 'form-control'}),
            'prod_price': forms.NumberInput(attrs={'class': 'form-control'}),
            'prod_size': forms.TextInput(attrs={'class': 'form-control'}),
            'prod_stock': forms.NumberInput(attrs={'class': 'form-control'}),
            'prod_enddate': forms.DateInput(attrs={'class': 'form-control'}),
            'prod_deleted': forms.NumberInput(attrs={'class': 'form-control'}),
            'prod_image': forms.TextInput(attrs={'class': 'form-control'}),   
        }


class SupplierForm(forms.ModelForm):
    class Meta:
        model = Suppliers
        fields = ['sup_companyname', 'sup_email', 'sup_phone', 'sup_website', 'sup_contactname']
        widgets = {
            'sup_companyname': forms.TextInput(attrs={'class': 'form-control'}),
            'sup_email': forms.EmailInput(attrs={'class': 'form-control'}),
            'sup_phone': forms.TextInput(attrs={'class': 'form-control'}),
            'sup_website': forms.TextInput(attrs={'class': 'form-control'}),
            'sup_contactname': forms.TextInput(attrs={'class': 'form-control'}),
        }

class ProductCategoryForm(forms.ModelForm):
    class Meta:
        model = ProductsCategories
        fields = ['cat_name', 'cat_desc']
        widgets = {
            'cat_name': forms.TextInput(attrs={'class': 'form-control'}),
            'cat_desc': forms.TextInput(attrs={'class': 'form-control'}),
        }        


class PromotionForm(forms.ModelForm):
    class Meta:
        model = Promotions
        fields = ['promo_name', 'promo_code', 'promo_title', 'promo_description', 'promo_discount', 'fk_company', 'fk_category', 'promo_datestart', 'promo_dateend', 'promo_picture']
        widgets = {
            'promo_name': forms.TextInput(attrs={'class': 'form-control'}),
            'promo_code': forms.NumberInput(attrs={'class': 'form-control'}),
            'promo_title': forms.TextInput(attrs={'class': 'form-control'}),
            'promo_description': forms.Textarea(attrs={'class': 'form-control'}),
            'promo_discount': forms.NumberInput(attrs={'class': 'form-control', 'max': '100', 'min': '1'}),
            'fk_company': forms.Select(attrs={'class': 'form-control'}),
            'fk_category': forms.Select(attrs={'class': 'form-control'}),
            'promo_datestart': forms.SelectDateWidget(attrs={'class': 'form-control'}),       
            'promo_dateend': forms.SelectDateWidget(attrs={'class': 'form-control'}),
            'promo_picture': forms.TextInput(attrs={'class': 'form-control'}),   
        }

class ServiceForm(forms.ModelForm):
    class Meta:
        model = Services
        fields = ['serv_name', 'serv_price', 'serv_description', 'serv_image']
        widgets = {
            'serv_name': forms.TextInput(attrs={'class': 'form-control'}),
            'serv_price': forms.NumberInput(attrs={'class': 'form-control'}),
            'serv_description': forms.Textarea(attrs={'class': 'form-control'}),
            'serv_image': forms.TextInput(attrs={'class': 'form-control', 'rows': '4'}),        
        }

class FAQForm(forms.ModelForm):
    class Meta:
        model = Faq
        fields = ['faq_question', 'faq_answer']
        widgets = {
            'faq_question': forms.TextInput(attrs={'class': 'form-control' }),       
            'faq_answer': forms.Textarea(attrs={'class': 'form-control' }),  
        }

class HomeImagesForm(forms.ModelForm):
    class Meta:
        model = InfosImgAcceuil
        fields = ['img_path']
        widgets = {     
            'img_path': forms.TextInput(attrs={'class': 'form-control'}),    
        }

class AchievementsForm(forms.ModelForm):
    class Meta:
        model = Achievements
        fields = ['fk_service', 'achiev_image']
        widgets = {     
            'fk_service': forms.Select(attrs={'class': 'form-control'}),
            'achiev_image': forms.TextInput(attrs={'class': 'form-control'}),    
        }   

class FileUploadForm(forms.Form):
    file1 = forms.FileField(label='Image 1', required=False)