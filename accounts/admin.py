from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from django.contrib.auth.models import User

# Показать стандартных пользователей
admin.site.unregister(User)  # сначала разрегистрируем
admin.site.register(User, UserAdmin)  # зарегистрируем снова