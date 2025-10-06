from django.shortcuts import render, redirect
from django.contrib.auth import login as auth_login
from django.contrib.auth import logout as auth_logout
from .forms import MyUserChangeForm, MyUserCreationForm
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import PasswordChangeForm


# Create your views here.
def login(request):
    if request.method == "POST":
        form = AuthenticationForm(request, request.POST)
        if form.is_valid():
            auth_login(request, form.get_user())
            return redirect('books:index')
    else:
        form = AuthenticationForm()
    context = {
        'form' : form
    }
    return render(request, 'accounts/login.html', context)

def logout(request):
    auth_logout(request)
    return redirect('books:index')

# 회원가입
def signup(request):
    if request.method == "POST":
        form = MyUserCreationForm(request.POST)
        if form.is_vaild():
            form.save()
            return redirect('books:index')
    else:
        form = MyUserCreationForm()
    context = {
        'form':form
    }
    return render(request, 'accounts/signup.html', context)

# 정보수정
def update(request):
    if request.method == "POST":
        form = MyUserChangeForm(request.POST, instance=request.user)
        if form.is_vaild():
            form.save()
            return redirect('books:index')
    else:
        form = MyUserChangeForm(instance=request.user)
    context = {
        'form':form
    }
    return render(request, 'accounts/update.html', context)

@login_required
def delete(request):
    request.user.delete()
    auth_logout(request)
    return redirect('books:index')

# 비밀번호 바꾸기
@login_required
def change_password(request):
    if request.method == "POST":
        form = PasswordChangeForm(request.user, request.POST)
        if form.is_valid():
            form.save()
            return redirect('books:index')
    else:
        form = PasswordChangeForm(request.user)
    context = {
        'form':form
    }
    return render(request, 'accounts/password.html', context)