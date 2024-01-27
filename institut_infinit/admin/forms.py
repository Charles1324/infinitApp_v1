from django import forms
from .models import *

class InfosForm(forms.ModelForm):
    class Meta:
        model = Infos
        fields = ['info_name', 'info_description', 'info_adress', 'info_city', 'info_region', 'info_country', 'info_postal_code', 'info_phone', 'info_img_menu', 'info_img_favicon', 'info_img_rapport', 'info_tps', 'info_tvq']

class EmployeeForm(forms.ModelForm):
    class Meta:
        model = AuthUser
        fields = ['first_name', 'last_name', 'username', 'email', 'phone', 'address', 'region', 'country', 'city', 'postal_code', 'picture']
