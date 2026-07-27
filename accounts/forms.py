from django import forms
from django.contrib.auth import get_user_model
from django.contrib.auth.forms import UserCreationForm
from accounts.models import Profile


class RegistrationForm(UserCreationForm):
    phone = forms.CharField(label='Номер телефона', max_length=20)
    password1 = forms.CharField(label='Пароль', widget=forms.PasswordInput)
    password2 = forms.CharField(label='Подтверждение пароля', widget=forms.PasswordInput)

    class Meta:
        model = get_user_model()
        fields = [
            'username',
            'phone',
            'password1',
            'password2',
        ]
        labels = {
            'username': 'Имя пользователя',
        }


class ConfirmCodeForm(forms.Form):
    code = forms.CharField(label='Код подтверждения из смс', max_length=6)


class ProfileForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['phone']
        labels = {
            'phone': 'Телефон',
        }
