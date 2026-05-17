from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

app_name = "core"

urlpatterns = [

    # ============================
    # VISTAS PROPIAS DEL SISTEMA
    # ============================
    path('', views.home_view, name='dashboard'),
    path("login/", views.login_view, name="login"),
    path("logout/", views.logout_view, name="logout"),
    path("create-user/", views.create_user_view, name="create_user"),
    path("empresa/", views.empresa_config, name="empresa_config"),
    path("empresa/activar/<int:pk>/", views.empresa_activar, name="empresa_activar"),
    path("perfil/", views.perfil_view, name="perfil"),
    path("staff/nuevo/", views.staff_create, name="staff_create"),
    path("correo/", views.email_config, name="email_config"),

    # ============================
    # RECUPERAR CONTRASEÑA
    # ============================
    path(
        "password_reset/",
        auth_views.PasswordResetView.as_view(
            template_name="core/password_reset.html"
        ),
        name="password_reset"
    ),

    path(
        "password_reset/done/",
        auth_views.PasswordResetDoneView.as_view(
            template_name="core/password_reset_done.html"
        ),
        name="password_reset_done"
    ),

    path(
        "reset/<uidb64>/<token>/",
        auth_views.PasswordResetConfirmView.as_view(
            template_name="core/password_reset_confirm.html"
        ),
        name="password_reset_confirm"
    ),

    path(
        "reset/done/",
        auth_views.PasswordResetCompleteView.as_view(
            template_name="core/password_reset_complete.html"
        ),
        name="password_reset_complete"
    ),
    path(
        "password_change/",
        auth_views.PasswordChangeView.as_view(
            template_name="core/password_change.html",
            success_url="/core/password_change/done/"
        ),
        name="password_change"
    ),
    path(
        "password_change/done/",
        auth_views.PasswordChangeDoneView.as_view(
            template_name="core/password_change_done.html"
        ),
        name="password_change_done"
    ),
    
    path("signup/", views.create_user_view, name="signup"),

]
