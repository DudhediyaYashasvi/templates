from django.shortcuts import render

# Create your views here.
def login_view(request):
    return render(request, 'app1/login.html')
def resume_view(request):
    return render(request, 'app1/Resume_prac.html')
def home_view(request):
    return render(request, 'app1/home.html')
def register_view(request):
    return render(request, 'app1/register.html')
def contact_view(request):
    return render(request, 'app1/contact.html')
def about_view(request):
    return render(request, 'app1/about.html')
