from django.shortcuts import render,redirect
from app.models import product
from django.contrib.auth.models import User
from django.contrib.auth import login, logout ,authenticate


# Create your views here.
def index_page(request):
     return render(request,'index.html')
def project_page(request):
     return render(request,'project.html')
def about_page(request):
     return render(request,'about.html')
def start_page(request):
     return render(request,'start.html')
def product_page(request):
     a=product.objects.all()
     return render(request,'product.html',{'a':a})
def productdetail_page(request,id):
     b=product.objects.get(id=id)
     return render(request,'product_detail.html',{'b':b})
def signup_page(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        if password==confirm_password:
            user = User.objects.create_user(
                username=username,
                email=email,
                password=password
            )
            user.save()
            return redirect('login')
        else:
             return redirect('signup')

    return render(request, 'signup.html')

def login_page(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        password = request.POST.get('password')
        email = request.POST.get('email')
        user = authenticate(request, username=name,email=email, password=password)

        if user is not None:
            login(request, user)
            return redirect('index')
        else:
            return redirect('login')

    return render(request, 'login.html')
def logout_page(request):
     logout(request)
     return redirect('login')


