from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.contrib import messages
from .forms import UserRegisterForm
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth.models import User
from .forms import ProfileCompletionForm
from .models import Profile
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages

@login_required
def compact_profile(request):
    """
    Компактная страница профиля с логином и почтой
    """
    user = request.user

    context = {
        'user': user,
        'has_profile': hasattr(user, 'profile'),
        'profile': getattr(user, 'profile', None),
    }

    return render(request, 'account/compact_profile.html', context)

@login_required
def complete_profile(request):
    """
    Страница заполнения профиля после регистрации
    Показывает логин пользователя и форму для заполнения
    """
    # Получаем или создаем профиль
    profile, created = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = ProfileCompletionForm(request.POST, request.FILES, instance=profile)

        if form.is_valid():
            form.save()
            messages.success(request, 'Профиль успешно сохранен!')
            return redirect('profile_detail', username=request.user.username)
        else:
            messages.error(request, 'Пожалуйста, исправьте ошибки в форме.')
    else:
        form = ProfileCompletionForm(instance=profile)

    context = {
        'form': form,
        'profile': profile,
        'current_user': request.user
    }

    return render(request, 'accounts/complete_profile_with_login.html', context)


def profile_detail(request, username):
    """
    Публичная страница профиля пользователя
    """
    user = get_object_or_404(User, username=username)
    profile = get_object_or_404(Profile, user=user)

    context = {
        'profile_user': user,
        'profile': profile,
        'is_owner': request.user == user
    }

    return render(request, 'accounts/profile_detail.html', context)


@login_required
def profile_edit(request):
    """
    Редактирование профиля
    """
    profile = request.user.profile

    if request.method == 'POST':
        form = ProfileCompletionForm(request.POST, request.FILES, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Профиль успешно обновлен!')
            return redirect('profile_detail', username=request.user.username)
    else:
        form = ProfileCompletionForm(instance=profile)

    return render(request, 'accounts/profile_edit.html', {'form': form})



def register(request):
    if request.method == 'POST':
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Аккаунт создан для {username}!')
            login(request, user)  # Автоматический вход после регистрации
            return redirect('home')
    else:
        form = UserRegisterForm()
    return render(request, 'accounts/signup.html', {'form': form})

def profile(request):
    return render(request, 'accounts/profile.html')