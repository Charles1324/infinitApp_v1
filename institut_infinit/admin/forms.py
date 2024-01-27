from django import forms
from .models import Infos, AuthUser

class InfosForm(forms.ModelForm):
    class Meta:
        model = Infos
        fields = ['info_name', 'info_description', 'info_adress', 'info_city', 'info_region', 'info_country', 'info_postal_code', 'info_phone', 'info_img_menu', 'info_img_favicon', 'info_img_rapport', 'info_tps', 'info_tvq']

class UserForm(forms.ModelForm):
    class Meta:
        model = AuthUser
        fields = ['username', 'first_name', 'last_name', 'email', 'phone', 'address', 'city', 'region', 'country', 'postal_code', 'picture']
