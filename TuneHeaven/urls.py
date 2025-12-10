from django.conf.urls import handler404
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('main.urls'), name='Home'),
    path('accounts/', include('allauth.urls')),
    path('profile/', include('accounts.urls')),
    path('vacancies/', include('vacancies.urls')),
]