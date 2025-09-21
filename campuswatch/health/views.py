from django.shortcuts import render
from .models import health


# Create your views here.


def home(request):
    health_problems = health.objects.all()
    context = {'healths': health_problems}
    return render(request, 'health/home.html', context)

def health_data(request, pk):
    health_problem = health.objects.get(id=pk)
    context = {'health': health_problem}
    return render(request, 'health/health.html', context)