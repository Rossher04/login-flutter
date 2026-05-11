from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.views import APIView

from .models import Rol, Usuario
from .serializers import (
    LoginSerializer,
    RolSerializer,
    UsuarioCreateUpdateSerializer,
    UsuarioSerializer,
)


class LoginView(APIView):
    def post(self, request):
        serializer = LoginSerializer(data=request.data)

        if not serializer.is_valid():
            error_message = next(iter(serializer.errors.values()))[0]
            return Response(
                {"error": error_message},
                status=status.HTTP_400_BAD_REQUEST,
            )

        correo = serializer.validated_data["correo"]
        contrasena = serializer.validated_data["contrasena"]

        try:
            usuario = Usuario.objects.select_related("rol").get(correo=correo)
        except Usuario.DoesNotExist:
            return Response(
                {"error": "Correo o contrasena incorrectos"},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        if not usuario.verificar_contrasena(contrasena):
            return Response(
                {"error": "Correo o contrasena incorrectos"},
                status=status.HTTP_401_UNAUTHORIZED,
            )

        if not usuario.estado:
            return Response(
                {"error": "Usuario inactivo, contacta al administrador"},
                status=status.HTTP_403_FORBIDDEN,
            )

        return Response(
            {
                "mensaje": "Login exitoso",
                "usuario": UsuarioSerializer(usuario).data,
            },
            status=status.HTTP_200_OK,
        )


class RolListCreateView(generics.ListCreateAPIView):
    queryset = Rol.objects.all().order_by("id")
    serializer_class = RolSerializer


class RolDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Rol.objects.all()
    serializer_class = RolSerializer


class UsuarioListCreateView(generics.ListCreateAPIView):
    queryset = Usuario.objects.select_related("rol").all().order_by("id")

    def get_serializer_class(self):
        if self.request.method == "POST":
            return UsuarioCreateUpdateSerializer
        return UsuarioSerializer

    def create(self, request, *args, **kwargs):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        usuario = serializer.save()
        return Response(UsuarioSerializer(usuario).data, status=status.HTTP_201_CREATED)


class UsuarioDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Usuario.objects.select_related("rol").all()

    def get_serializer_class(self):
        if self.request.method in ["PUT", "PATCH"]:
            return UsuarioCreateUpdateSerializer
        return UsuarioSerializer

    def update(self, request, *args, **kwargs):
        partial = kwargs.pop("partial", False)
        instance = self.get_object()
        serializer = self.get_serializer(instance, data=request.data, partial=partial)
        serializer.is_valid(raise_exception=True)
        usuario = serializer.save()
        return Response(UsuarioSerializer(usuario).data, status=status.HTTP_200_OK)
