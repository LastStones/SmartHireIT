from django.db import models
from django.contrib.auth.models import User
from django.urls import reverse


class Vacancy(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    title = models.CharField(max_length=200, verbose_name='Должность')
    description = models.TextField(verbose_name='Описание')
    salary = models.CharField(max_length=100, blank=True, verbose_name='Зарплата')
    city = models.CharField(max_length=100, verbose_name='Город')
    experience = models.CharField(max_length=100, blank=True, verbose_name='Опыт')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

    def get_absolute_url(self):
        return reverse('vacancy_detail', kwargs={'pk': self.pk})


class Resume(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    position = models.CharField(max_length=200, verbose_name='Желаемая должность')
    about = models.TextField(verbose_name='О себе')
    experience = models.TextField(verbose_name='Опыт работы')
    salary = models.CharField(max_length=100, blank=True, verbose_name='Ожидаемая зарплата')
    city = models.CharField(max_length=100, verbose_name='Город')
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.position} - {self.user.username}"

    def get_absolute_url(self):
        return reverse('resume_detail', kwargs={'pk': self.pk})