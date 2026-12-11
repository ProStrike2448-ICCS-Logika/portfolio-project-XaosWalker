from django.contrib.auth import views, login
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib import messages
from django.views.generic import CreateView, TemplateView
from django.shortcuts import redirect
from django.urls import reverse_lazy
from django.forms import BaseModelForm

from .forms import CustomUserCreationForm

class LoginView(views.LoginView):
    template_name = 'auth/login.html'
    redirect_authenticated_user = True

    def form_valid(self, form):
        messages.success(self.request, 'Ви успішно увійшли в систему.')
        return super().form_valid(form)


class LogoutView(views.LogoutView):
    next_page = 'login'

    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        messages.success(request, 'Ви успішно вийшли з системи.')
        return response


class RegisterView(CreateView):
    template_name = 'auth/register.html'
    form_class = CustomUserCreationForm

    def form_valid(self, form:BaseModelForm):
        user = form.save()
        login(self.request, user)
        return redirect(reverse_lazy('rest:index'))


class ProfileView(LoginRequiredMixin, TemplateView):
    template_name = 'auth/profile.html'
    login_url = 'login'