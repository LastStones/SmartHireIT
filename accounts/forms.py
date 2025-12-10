from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django import forms
from .models import Profile
from django.utils.translation import gettext_lazy as _


class ProfileCompletionForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['first_name', 'last_name', 'patronymic', 'bio', 'avatar', 'phone', 'city']
        widgets = {
            'first_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': _('Введите ваше имя')
            }),
            'last_name': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': _('Введите вашу фамилию')
            }),
            'patronymic': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': _('Введите ваше отчество (необязательно)')
            }),
            'bio': forms.Textarea(attrs={
                'class': 'form-input',
                'placeholder': _('Расскажите немного о себе...'),
                'rows': 4
            }),
            'phone': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': _('+7 (XXX) XXX-XX-XX')
            }),
            'city': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': _('Ваш город')
            }),
            'avatar': forms.FileInput(attrs={
                'class': 'form-input-file',
                'accept': 'image/*'
            }),
        }
        labels = {
            'first_name': _('Имя'),
            'last_name': _('Фамилия'),
            'patronymic': _('Отчество'),
            'bio': _('О себе'),
            'avatar': _('Аватар'),
            'phone': _('Телефон'),
            'city': _('Город'),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        # Делаем поля обязательными
        self.fields['first_name'].required = True
        self.fields['last_name'].required = True
        self.fields['bio'].required = True


class UserRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        if commit:
            user.save()
        return user