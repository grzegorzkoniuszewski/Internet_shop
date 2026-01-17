from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from .models import UserAccount


class FormStyleMixin:
    def apply_style(self):
        for field_name, field in self.fields.items():
            field.widget.attrs.update({
                'class': 'form-control',
                'placeholder': field.label or field_name.capitalize()
            })


class RegistrationForm(UserCreationForm, FormStyleMixin):
    email = forms.EmailField(required=True, label="Adres e-mail")

    class Meta(UserCreationForm.Meta):
        model = UserAccount
        fields = ("username", "email", "city", "address")

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.apply_style()


class LoginForm(AuthenticationForm, FormStyleMixin):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.apply_style()
        self.fields['username'].widget.attrs.update({'autofocus': True})


class ProfileUpdateForm(forms.ModelForm, FormStyleMixin):
    class Meta:
        model = UserAccount
        fields = ("username", "email", "city", "address", "avatar")
        labels = {
            'username': 'Nazwa użytkownika',
            'email': 'Adres e-mail',
            'city': 'Miasto',
            'address': 'Adres zamieszkania',
            'avatar': 'Zdjęcie profilowe',
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.apply_style()
        self.fields['email'].required = True