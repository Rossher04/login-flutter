from django.urls import path

from .views import (
    LoginView,
    RolDetailView,
    RolListCreateView,
    UsuarioDetailView,
    UsuarioListCreateView,
)

urlpatterns = [
    path("login/", LoginView.as_view(), name="login"),
    path("roles/", RolListCreateView.as_view(), name="rol-list-create"),
    path("roles/<int:pk>/", RolDetailView.as_view(), name="rol-detail"),
    path("usuarios/", UsuarioListCreateView.as_view(), name="usuario-list-create"),
    path("usuarios/<int:pk>/", UsuarioDetailView.as_view(), name="usuario-detail"),
]

#GET http://127.0.0.1:8000/api/roles/ lista roles
# POST http://127.0.0.1:8000/api/roles/ crea rol
# GET http://127.0.0.1:8000/api/roles/1/ obtiene un rol
# PUT/PATCH/DELETE http://127.0.0.1:8000/api/roles/1/ edita o elimina un rol
# GET http://127.0.0.1:8000/api/usuarios/ lista usuarios
# POST http://127.0.0.1:8000/api/usuarios/ crea usuario
# GET http://127.0.0.1:8000/api/usuarios/1/ obtiene un usuario
# PUT/PATCH/DELETE http://127.0.0.1:8000/api/usuarios/1/ edita o elimina un usuario
# POST http://127.0.0.1:8000/api/login/ hace login