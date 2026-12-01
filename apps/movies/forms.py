from django import forms
from .models import RegistroClinico

class RegistroClinicoForm(forms.ModelForm):
    class Meta:
        model = RegistroClinico
        fields = '__all__'

class LoginForm(forms.Form):
    username = forms.CharField(label='Usuario')
    password = forms.CharField(widget=forms.PasswordInput, label="Contraseña")