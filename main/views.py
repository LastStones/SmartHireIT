from django.db.models.fields import return_None
from django.shortcuts import render, HttpResponse
from django.views.generic import CreateView


# Create your views here.
def main(request):
    return render(request, "index.html")

def pageNotFound(request, exeption):
    return HttpResponse("Страница не найдена")