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

class FileUploadForm(forms.Form):
    file1 = forms.FileField(label='Image 1', required=False)

class GiftcardForm(forms.ModelForm):
    class Meta:
        model = Giftcards
        fields = ['gift_balance']
        widgets = {
            
            'gift_balance': forms.TextInput(attrs={'class': 'form-control' , 'placeholder': 'Montant de la carte cadeau' }), 
        }
    def clean_gift_balance(self):
            gift_balance = self.cleaned_data['gift_balance']
            if gift_balance <= 0:
                raise forms.ValidationError("Le montant ne peut pas être négatif ou 0")
            return gift_balance