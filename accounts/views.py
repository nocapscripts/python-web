from asyncio.windows_events import NULL

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from django.shortcuts import redirect, render


def register(request):
    """Sign up a new user and log them in immediately."""
    if request.user.is_authenticated:
        return redirect("home")

    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect("home")
    else:
        form = UserCreationForm()

    return render(request, "registration/register.html", {"form": form})


@login_required
def home(request):
    """A simple protected page only logged-in users can see."""
    return render(request, "accounts/home.html")


def test(request):
    """TEST PAGE"""
    return render(request, "page/test.html")
