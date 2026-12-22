from django.contrib.auth.views import LoginView, LogoutView
from django.views.generic import TemplateView, DetailView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.utils.translation import gettext_lazy
from django.urls import reverse, reverse_lazy
from utils.views import IsOwner, DjangoBreadcrumbsMixin
from . import models, forms

class Index(DjangoBreadcrumbsMixin, TemplateView):
  template_name = 'account/index.html'
  crumbles = DjangoBreadcrumbsMixin.get_target_crumbles(
    url_name='account:index',
    title=gettext_lazy('Home'),
  )

class LoginPage(DjangoBreadcrumbsMixin, LoginView):
  template_name = 'account/login.html'
  redirect_authenticated_user = True
  form_class = forms.LoginForm
  crumbles = DjangoBreadcrumbsMixin.get_target_crumbles(
    url_name='account:login',
    title=gettext_lazy('Login'),
    parent_view_class=Index,
  )

class LogoutPage(LogoutView):
  next_page = reverse_lazy("account:index")

class UserProfilePage(LoginRequiredMixin, DjangoBreadcrumbsMixin, IsOwner, DetailView):
  raise_exception = True
  model = models.PortfolioUser
  template_name = 'account/user_profile.html'
  context_object_name = 'owner'
  crumbles = DjangoBreadcrumbsMixin.get_target_crumbles(
    url_name='account:user_profile',
    title=gettext_lazy('User profile'),
    parent_view_class=Index,
    url_keys=['pk'],
  )