from django.urls import path

from . import views


urlpatterns = [
    path("", views.home, name="home"),
    path("accounts/login/", views.login_view, name="login"),
    path("accounts/register/", views.register_view, name="register"),
    path("accounts/forgot-password/", views.forgot_password, name="password_reset"),
    path("dashboard/", views.dashboard, name="dashboard"),
]
