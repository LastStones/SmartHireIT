from django import forms
from .models import Vacancy, Resume

class VacancyForm(forms.ModelForm):
    class Meta:
        model = Vacancy
        fields = ['title', 'description', 'salary', 'city', 'experience']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Например: Frontend разработчик'}),
            'description': forms.Textarea(attrs={'class': 'form-textarea', 'rows': 6, 'placeholder': 'Опишите вакансию...'}),
            'salary': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Например: от 300 000 ₸'}),
            'city': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Город'}),
            'experience': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Например: 1-3 года'}),
        }

class ResumeForm(forms.ModelForm):
    class Meta:
        model = Resume
        fields = ['position', 'about', 'experience', 'salary', 'city']
        widgets = {
            'position': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Например: Python разработчик'}),
            'about': forms.Textarea(attrs={'class': 'form-textarea', 'rows': 4, 'placeholder': 'Расскажите о себе...'}),
            'experience': forms.Textarea(attrs={'class': 'form-textarea', 'rows': 6, 'placeholder': 'Опишите ваш опыт работы'}),
            'salary': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Например: от 400 000 ₸'}),
            'city': forms.TextInput(attrs={'class': 'form-input', 'placeholder': 'Город проживания'}),
        }