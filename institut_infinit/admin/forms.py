from django import forms
from .models import *

class InfosForm(forms.ModelForm):
    class Meta:
        model = Infos
        fields = ['info_name', 'info_description', 'info_adress', 'info_city', 'info_region', 'info_country', 'info_postal_code', 'info_phone', 'info_img_menu', 'info_img_favicon', 'info_img_rapport', 'info_tps', 'info_tvq']

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = AuthUser
        fields = ['first_name', 'last_name', 'email', 'phone', 'address', 'region', 'country', 'city', 'postal_code', 'picture']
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

class FileUploadForm(forms.Form):
    file1 = forms.FileField(label='Image 1', required=False)