from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from .forms import CustomUserCreationForm


def signup_view(request): 
    if request.method == "POST":
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request,"Registration Successful.")
            return redirect("signin")
    else:
        form = CustomUserCreationForm()
    return render(request, "account/signup_form.html", {"form":form})


def signin_view(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, "signin successfully !!")
            return redirect("item_list")
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()

    return render(request, "account/signin_form.html", {"form": form})


@login_required(login_url='signin')
def profile_view(request):
    return render(request, "account/profile.html")


@login_required(login_url='signin')
def signout_view(request):
    logout(request)
    messages.success(request, "You have been signout successfully.")
    return redirect("signin")

def forgot_password(request):
    if request.method == "POST":
        email = request.POST.get("email")
        # Add your password reset logic here
        messages.success(request,"If an account with this email exists, a password reset link has been sent.")
    return render(request, "account/forgot_password.html")