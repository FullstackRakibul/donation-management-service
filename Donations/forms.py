from django import forms
from .models import *

class DonationRequestForm(forms.ModelForm):

    class Meta:
        model = DonationRequest

        fields = '__all__'




class DonationForm (forms.ModelForm):
    class Meta:
        model= Donation
        fields='__all__'



class ZakatForm(forms.ModelForm):
    class Meta:
        model = Zakat
        fields = '__all__'
