from django.shortcuts import render, redirect

# Create your views here.
from django.http import HttpResponse
from .models import Students
from .forms import studentForm

def home(request):
    return render(request, "home.html")

def dashboard(request):
    return render(request, "dashboard.html")

def add_students(request):
    form = studentForm(request.POST or None)
    if form.is_valid():
        form.save()
        return redirect('view_patients')
    return render(request, 'form.html', {'form':form})

def view_students(request):
    students = Students.objects.all()
    return render (request, 'list.html', {'students':students})

def delete_students(request, id):
    Students.objects.get(id=id).delete()
    return redirect('view_patients')