from .models import User
from django import forms
from django.forms import ModelForm, TextInput, EmailInput, PasswordInput

class UserRegister(ModelForm): 
    class  Meta:
        model = User  
        fields = ('username', 'email', 'password') 
        
        widgets = {  
            'username': TextInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ведите Имя'
                }),
            'email': EmailInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ведите Email'
                }),
            'password': PasswordInput(attrs={
                'class': 'form-control',
                'placeholder': 'Ведите пароль'
                })
            }
        
    def save(self, commit=True):
        user = super().save(commit=False)
        user.set_password(self.cleaned_data["password"])  
        if commit:
            user.save()
        return user

class LoginForm(forms.Form): 
    username = forms.CharField(
        max_length=150,
        widget=forms.TextInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введите Имя'
        })
    )
    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control',
            'placeholder': 'Введите пароль'
        })
    )