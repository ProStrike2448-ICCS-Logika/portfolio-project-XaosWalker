from django.contrib.auth import views, login
from django.views.generic import CreateView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.forms import BaseModelForm

from .forms import CustomUserCreationForm

class LoginView(views.LoginView):
    template_name = 'auth/login.html'
    redirect_authenticated_user = True


class LogoutView(views.LogoutView):
    next_page = 'login'


class RegisterView(CreateView):
    template_name = 'auth/register.html'
    form_class = CustomUserCreationForm

    def form_valid(self, form:BaseModelForm):
        user = form.save()
        login(self.request, user)
        return redirect(reverse_lazy('rest:index'))