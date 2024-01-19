from django.shortcuts import render

def index(request):   
    return render(request, "admin/index.html")

def dashboard(request):   
    return render(request, "admin/dashboard.html")