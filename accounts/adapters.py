from allauth.account.adapter import DefaultAccountAdapter
from django.urls import reverse
from django.conf import settings


class CustomAccountAdapter(DefaultAccountAdapter):
    def get_login_redirect_url(self, request):
        """
        После успешного входа - на страницу профиля
        """
        if hasattr(request.user, 'profile') and not request.user.profile.profile_completed:
            return reverse('complete_profile')
        return '/'

    def get_signup_redirect_url(self, request):
        """
        После успешной регистрации - на заполнение профиля
        """
        return reverse('complete_profile')

    def save_user(self, request, user, form, commit=True):
        """
        Сохраняем пользователя и создаем профиль
        """
        user = super().save_user(request, user, form, commit=False)

        if commit:
            user.save()
            # Создаем профиль для пользователя
            from .models import Profile
            Profile.objects.create(user=user)

        return user