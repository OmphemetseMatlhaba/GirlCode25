from django.shortcuts import render

def home(request):
    return render(request, 'home.html')

def rewards(request):
    return render(request, 'rewards.html')

def insights(request):
    return render(request, 'insights.html')

def digest(request):
    return render(request, 'digest.html')

def dashboard(request):
    return render(request, 'dashboard.html')

def browser(request):
    return render(request, 'browser.html')