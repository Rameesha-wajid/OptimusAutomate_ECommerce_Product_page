from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages

def register(request):

    if request.method == 'POST':

        form = UserCreationForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(
                request,
                "Account created successfully. Please login."
            )

            return redirect('/login/')

        else:
            print(form.errors)   # DEBUG

    else:
        form = UserCreationForm()

    return render(
        request,
        'register.html',
        {'form': form}
    )

def user_login(request):
    if request.user.is_authenticated:
        logout(request)
    
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        
        user = authenticate(
            request,
            username=username,
            password=password
        )
        
        if user is not None:
            login(request, user)
            messages.success(
                request,
                f"Welcome {username}!"
            )
            return redirect('/')
        else:
            messages.error(
                request,
                "Invalid username or password."
            )
    
    return render(request, 'login.html')

def user_logout(request):
    logout(request)
    messages.success(
        request,
        "Logged out successfully."
    )
    return redirect('/login/')