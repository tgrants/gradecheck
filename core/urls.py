from django.urls import path
from django.contrib.auth import views as auth_views
from django.views.generic.base import RedirectView
from . import views
from .forms import LoginForm


urlpatterns = [
	path('', views.home, name='home'),
	path('login/', auth_views.LoginView.as_view(template_name='login.html', authentication_form=LoginForm), name='login'),
	path('logout/', auth_views.LogoutView.as_view(), name='logout'),
	path('profile/', views.profile_view, name='profile'),
	path('password_change/', RedirectView.as_view(url='/profile/', permanent=False)),
	path('password_change/done/', RedirectView.as_view(url='/profile/', permanent=False)),
]
