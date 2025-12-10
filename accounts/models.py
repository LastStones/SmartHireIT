from django.contrib.auth.models import AbstractUser, Group, Permission
from django.db import models
from django.contrib.auth.models import User
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils.translation import gettext_lazy as _
import os


class CustomUser(AbstractUser):
    phone = models.CharField(max_length=20, blank=True, verbose_name=_('Телефон'))
    avatar = models.ImageField(upload_to='avatars/', blank=True, null=True, verbose_name=_('Аватар'))

    # Добавьте эти поля для решения конфликта
    groups = models.ManyToManyField(
        Group,
        verbose_name=_('Группы'),
        blank=True,
        help_text=_('Группы, к которым принадлежит пользователь.'),
        related_name='customuser_set',  # Изменено
        related_query_name='user'
    )

    user_permissions = models.ManyToManyField(
        Permission,
        verbose_name=_('Права пользователя'),
        blank=True,
        help_text=_('Специальные права для пользователя.'),
        related_name='customuser_set',  # Изменено
        related_query_name='user'
    )

    def __str__(self):
        return self.username or self.email


def user_avatar_path(instance, filename):
    # Загружаем аватарки в папку avatars/user_id/
    return f'avatars/user_{instance.user.id}/{filename}'


class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='profile', verbose_name=_('Пользователь'))

    # ФИО
    first_name = models.CharField(_('Имя'), max_length=50, blank=True)
    last_name = models.CharField(_('Фамилия'), max_length=50, blank=True)
    patronymic = models.CharField(_('Отчество'), max_length=50, blank=True)

    # Описание/биография
    bio = models.TextField(_('О себе'), max_length=500, blank=True)

    # Аватар
    avatar = models.ImageField(
        _('Аватар'),
        upload_to=user_avatar_path,
        default='avatars/default.png',
        blank=True
    )

    # Контактные данные
    phone = models.CharField(_('Телефон'), max_length=20, blank=True)
    city = models.CharField(_('Город'), max_length=100, blank=True)

    # Дата создания и обновления
    created_at = models.DateTimeField(_('Создан'), auto_now_add=True)
    updated_at = models.DateTimeField(_('Обновлен'), auto_now=True)

    # Статус заполнения профиля
    profile_completed = models.BooleanField(_('Профиль заполнен'), default=False)

    class Meta:
        verbose_name = _('Профиль')
        verbose_name_plural = _('Профили')

    def __str__(self):
        return f'Профиль {self.user.username}'

    @property
    def full_name(self):
        """Полное ФИО"""
        parts = [self.last_name, self.first_name, self.patronymic]
        return ' '.join(filter(None, parts)).strip()

    def save(self, *args, **kwargs):
        # Автоматически проверяем заполненность профиля
        if (self.first_name and self.last_name and self.bio and self.avatar != 'avatars/default.png'):
            self.profile_completed = True
        else:
            self.profile_completed = False
        super().save(*args, **kwargs)


# Сигналы для автоматического создания профиля
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user=instance)


@receiver(post_save, sender=User)
def save_user_profile(sender, instance, **kwargs):
    if hasattr(instance, 'profile'):
        instance.profile.save()