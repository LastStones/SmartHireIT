from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Vacancy, Resume
from .forms import VacancyForm, ResumeForm

# vacancies/views.py
from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import Vacancy


@login_required
def vacancy_update(request, pk):
    vacancy = get_object_or_404(Vacancy, pk=pk)

    # Проверяем, что пользователь является автором вакансии
    if vacancy.user != request.user:
        messages.error(request, 'Вы не можете редактировать эту вакансию')
        return redirect('vacancies:vacancy_list')

    if request.method == 'POST':
        form = VacancyForm(request.POST, instance=vacancy)
        if form.is_valid():
            form.save()
            messages.success(request, 'Вакансия успешно обновлена!')
            return redirect('vacancies:vacancy_detail', pk=vacancy.pk)
    else:
        form = VacancyForm(instance=vacancy)

    return render(request, 'vacancies/vacancy_form.html', {'form': form})

@login_required
def vacancy_delete(request, pk):
    vacancy = get_object_or_404(Vacancy, pk=pk)

    # Проверяем, что пользователь является автором вакансии
    if vacancy.user != request.user:
        messages.error(request, 'Вы не можете удалить эту вакансию')
        return redirect('vacancies:vacancy_list')

    if request.method == 'POST':
        vacancy.delete()
        messages.success(request, 'Вакансия успешно удалена')
        return redirect('vacancies:vacancy_list')

    return render(request, 'vacancies/vacancy_confirm_delete.html', {'vacancy': vacancy})

# Вакансии
def vacancy_list(request):
    vacancies = Vacancy.objects.all().order_by('-created_at')
    return render(request, 'vacancies/vacancy_list.html', {'vacancies': vacancies})

def vacancy_detail(request, pk):
    vacancy = get_object_or_404(Vacancy, pk=pk)
    return render(request, 'vacancies/vacancy_detail.html', {'vacancy': vacancy})

@login_required
def vacancy_create(request):
    if request.method == 'POST':
        form = VacancyForm(request.POST)
        if form.is_valid():
            vacancy = form.save(commit=False)
            vacancy.user = request.user
            vacancy.save()
            messages.success(request, 'Вакансия успешно создана!')
            return redirect('vacancies', pk=vacancy.pk)
    else:
        form = VacancyForm()
    return render(request, 'vacancies/vacancy_form.html', {'form': form})

@login_required
def vacancy_edit(request, pk):
    vacancy = get_object_or_404(Vacancy, pk=pk, user=request.user)
    if request.method == 'POST':
        form = VacancyForm(request.POST, instance=vacancy)
        if form.is_valid():
            form.save()
            messages.success(request, 'Вакансия обновлена!')
            return redirect('vacancies', pk=vacancy.pk)
    else:
        form = VacancyForm(instance=vacancy)
    return render(request, 'vacancies/vacancy_form.html', {'form': form})

@login_required
def vacancy_delete(request, pk):
    vacancy = get_object_or_404(Vacancy, pk=pk, user=request.user)
    if request.method == 'POST':
        vacancy.delete()
        messages.success(request, 'Вакансия удалена!')
        return redirect('vacancy_list')
    return render(request, 'vacancies/vacancy_confirm_delete.html', {'vacancy': vacancy})

# Резюме
def resume_list(request):
    resumes = Resume.objects.all().order_by('-created_at')
    return render(request, 'vacancies/resume_list.html', {'resumes': resumes})

def resume_detail(request, pk):
    resume = get_object_or_404(Resume, pk=pk)
    return render(request, 'vacancies/resume_detail.html', {'resume': resume})

@login_required
def resume_create(request):
    if request.method == 'POST':
        form = ResumeForm(request.POST)
        if form.is_valid():
            resume = form.save(commit=False)
            resume.user = request.user
            resume.save()
            messages.success(request, 'Резюме успешно создано!')
            return redirect('resume_detail', pk=resume.pk)
    else:
        form = ResumeForm()
    return render(request, 'vacancies/resume_form.html', {'form': form})

@login_required
def resume_edit(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    if request.method == 'POST':
        form = ResumeForm(request.POST, instance=resume)
        if form.is_valid():
            form.save()
            messages.success(request, 'Резюме обновлено!')
            return redirect('resume_detail', pk=resume.pk)
    else:
        form = ResumeForm(instance=resume)
    return render(request, 'vacancies/resume_form.html', {'form': form})

@login_required
def resume_delete(request, pk):
    resume = get_object_or_404(Resume, pk=pk, user=request.user)
    if request.method == 'POST':
        resume.delete()
        messages.success(request, 'Резюме удалено!')
        return redirect('resume_list')
    return render(request, 'vacancies/resume_confirm_delete.html', {'resume': resume})