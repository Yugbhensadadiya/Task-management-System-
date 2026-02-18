from django.views import View
from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.contrib.auth.models import User
from django.contrib.auth.mixins import LoginRequiredMixin
from django.views.generic import TemplateView


class SignupView(View):
    def get(self,request):
        return render(request,'signup.html')
    
    def post(self, request):
        username=request.POST.get('username')
        email=request.POST.get('email')
        password=request.POST.get('password')

        if User.objects.filter(username=username).exists():
            messages.error(request,"Username already exists")
            return redirect('signup')
        
        if User.objects.filter(email=email).exists():
            messages.error(request,"Email already Registered")
            return redirect('signup')
        
        User.objects.create_user(
            username=username,
            email=email,
            password=password
        )
        return redirect('login')
    
class LoginView(View):
    def get(self, request):
        return render(request,'login.html')

    def post(self,request):
        username=request.POST.get('username')
        password=request.POST.get('password')

        user=authenticate(request,username=username,password=password)
        
        if user is not None:
            login(request,user)
            return redirect('dashboard')
        else:
            messages.error(request,"Invalid Credentials")
            return redirect('login')

class LogoutView(View):
    def post(self,request):
        logout(request)
        return redirect('login')
    
class DashboardView(View):
    def get(self,request):
        if not request.user.is_authenticated:
            return redirect('login')
        return render(request, 'dashboard.html')

class HomeView(LoginRequiredMixin, TemplateView):
    template_name = "home.html"

class TaskView(LoginRequiredMixin, TemplateView):
    template_name = "task.html"

# Create your views here.

# class SignupView(View):
#     def get(self, request):
#         return render(request, 'signup.html')

#     def post(self, request):
#         username = request.POST.get('username')
#         email = request.POST.get('email')
#         password = request.POST.get('password')

#         # Prevent duplicate signup
#         if User.objects.filter(username=username).exists():
#             messages.error(request, "Username already exists")
#             return redirect('signup')
        
#         if User.objects.filter(email=email).exists():
#             messages.error(request, "Email already registered")
#             return redirect('signup')

#         User.objects.create_user(
#             username=username,
#             email=email,
#             password=password
#         )
#         messages.success(request, "Account created successfully")
#         return redirect('login')


# class LoginView(View):
#     def get(self, request):
#         return render(request, 'login.html')

#     def post(self, request):
#         username = request.POST.get('username')
#         password = request.POST.get('password')

#         user = authenticate(request, username=username, password=password)

#         if user:
#             login(request, user)
#             return redirect('dashboard')
#         else:
#             messages.error(request, "Invalid credentials")
#             return redirect('login')


# class LogoutView(View):
#     def get(self, request):
#         logout(request)
#         return redirect('login')


# class DashboardView(View):
#     def get(self, request):
#         if not request.user.is_authenticated:
#             return redirect('login')
#         return render(request, 'dashboard.html')