from django.urls import reverse_lazy
from django.shortcuts import redirect
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.messages.views import SuccessMessageMixin
from django.views.generic import CreateView, TemplateView, UpdateView

from .models import UserAccount
from .forms import RegistrationForm, LoginForm, ProfileUpdateForm


class RegisterView(CreateView):
    form_class = RegistrationForm
    template_name = 'registration.html'
    success_url = reverse_lazy('profile')

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect('profile')
        return super().dispatch(request, *args, **kwargs)

    def form_valid(self, form):
        response = super().form_valid(form)
        login(self.request, self.object)
        messages.success(self.request, 'Twoje konto zostało utworzone pomyślnie! Witaj w serwisie.')
        return response


class UserLoginView(LoginView):
    form_class = LoginForm
    template_name = 'login.html'
    redirect_authenticated_user = True

    def get_success_url(self):
        return self.request.GET.get('next', reverse_lazy('profile'))

    def form_valid(self, form):
        messages.success(self.request, f'Witaj ponownie, {form.cleaned_data.get("username")}!')
        return super().form_valid(form)

    def form_invalid(self, form):
        messages.error(self.request, 'Niepoprawna nazwa użytkownika lub hasło.')
        return super().form_invalid(form)


class UserLogoutView(LogoutView):
    next_page = reverse_lazy('login')

    def dispatch(self, request, *args, **kwargs):
        if request.user.is_authenticated:
            messages.info(request, 'Zostałeś pomyślnie wylogowany.')
        return super().dispatch(request, *args, **kwargs)


class ProfileView(LoginRequiredMixin, TemplateView):
    """Prosty widok wyświetlający dane zalogowanego użytkownika."""
    template_name = 'profile.html'


class ProfileUpdateView(LoginRequiredMixin, SuccessMessageMixin, UpdateView):
    model = UserAccount
    form_class = ProfileUpdateForm
    template_name = 'profile_edit.html'
    success_url = reverse_lazy('profile')
    success_message = "Twój profil został pomyślnie zaktualizowany."

    def get_object(self, queryset=None):
        return self.request.user