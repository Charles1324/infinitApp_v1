from django import forms
from .models import *

class CaisseClientForms(forms.ModelForm):
    total_credits = forms.IntegerField(label='Crédits', required=False, disabled=True, widget=forms.TextInput(attrs={'class': 'form-control'}))
    selected_customer_id = forms.IntegerField(widget=forms.HiddenInput() , required=False) 
  
    
    class Meta:
        model = AuthUser
        fields = ['first_name', 'last_name', 'email', 'phone']
        widgets = {
            'first_name': forms.TextInput(attrs={'class': 'form-control'}),
            'last_name': forms.TextInput(attrs={'class': 'form-control'}),
            'email': forms.EmailInput(attrs={'class': 'form-control'}),
            'phone': forms.TextInput(attrs={'class': 'form-control'}),
      
           
                      
           
        }



class CaisseServiceForms(forms.ModelForm):
    class Meta:
        model = Services
        fields = ['serv_name', 'serv_price',]
        widgets = {
            'serv_name': forms.TextInput(attrs={'class': 'form-control'}),
            'serv_price': forms.TextInput(attrs={'class': 'form-control'}),
        }



class GiftcardForm(forms.ModelForm):
    class Meta:
        model = Giftcards
        fields = ['gift_initial_value']
        labels = {
            'gift_initial_value': 'Montant de la carte cadeau',
        }
        widgets = {
            'gift_initial_value': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Montant de la carte cadeau'}),
        }

    def clean_gift_initial_value(self):
        gift_initial_value = self.cleaned_data.get('gift_initial_value')
        if gift_initial_value is not None:
            try:
                gift_initial_value = float(gift_initial_value)  
                if gift_initial_value <= 0:
                    raise forms.ValidationError("Le montant ne peut pas être négatif ou 0$")
            except ValueError:
                raise forms.ValidationError("Veuillez entrer un montant valide.")
        return gift_initial_value
    

    




       