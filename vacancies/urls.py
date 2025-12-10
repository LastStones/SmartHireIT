from django.urls import path
from . import views

app_name = 'vacancies'

urlpatterns = [
    # Вакансии
    path('', views.vacancy_list, name='vacancy_list'),
    path('<int:pk>/', views.vacancy_detail, name='vacancy_detail'),
    path('create/', views.vacancy_create, name='vacancy_create'),
    path('<int:pk>/edit/', views.vacancy_edit, name='vacancy_edit'),
    path('<int:pk>/update/', views.vacancy_update, name='vacancy_update'),
    path('<int:pk>/delete/', views.vacancy_delete, name='vacancy_delete'),

    # Резюме
    path('resumes/', views.resume_list, name='resume_list'),
    path('resumes/<int:pk>/', views.resume_detail, name='resume_detail'),
    path('resumes/create/', views.resume_create, name='resume_create'),
    path('resumes/<int:pk>/edit/', views.resume_edit, name='resume_edit'),
    path('resumes/<int:pk>/delete/', views.resume_delete, name='resume_delete'),
]