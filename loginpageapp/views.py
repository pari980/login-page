
from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.contrib.auth.decorators import login_required

def login_view(request):
    """Display and process the login form."""
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('home')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'loginpageapp/login.html', {'form': form})


def logout_view(request):
    """Log the user out and redirect to login page."""
    logout(request)
    return redirect('login')


@login_required(login_url='login')
def home(request):
    """Protected home page; requires login."""
    return render(request, 'loginpageapp/home.html')
