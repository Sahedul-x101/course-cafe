from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request,"home/home.html",{})

def course(request):
    template = "home/courses.html"
    return render(request, template, {})

def teacher(request):
    template = "home/teachers.html"
    return render(request, template,{})

def about(request):
    template = "home/teachers.html"
    return render(request, template, {})

def contact(request):
    template = "home/contact.html"
    return render(request, template, {})

