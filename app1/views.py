from django.shortcuts import render

# Create your views here.
def home_view(request):
    return render(request, 'app1/home.html')

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        print("Username:", username)
        print("Password:", password)

    return render(request, "login_form/login.html")


def register_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        print("Registered:", username, email)

    return render(request, "register/registration.html")
