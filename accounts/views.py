from django.contrib.auth import login
from django.shortcuts import redirect, render
from .forms import RegisterForm

# 3. Register, then sign in
def register(request):
    form = RegisterForm(request.POST or None)
    if form.is_valid():
        login(request, form.save())
        return redirect("doctor_list")
    return render(request, "registration/register.html", {"form": form})