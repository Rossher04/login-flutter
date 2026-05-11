from django.contrib.auth.hashers import check_password, identify_hasher, make_password
from django.db import models


class Rol(models.Model):
    nombre = models.CharField(max_length=100)
    descripcion = models.CharField(max_length=200)
    estado = models.BooleanField(default=True)
    fecha_add = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nombre


class Usuario(models.Model):
    nombre = models.CharField(max_length=50)
    correo = models.EmailField(unique=True)
    contrasena = models.CharField(max_length=255)
    estado = models.BooleanField(default=True)
    fecha_mod = models.DateTimeField(auto_now=True)
    rol = models.ForeignKey(Rol, on_delete=models.CASCADE, related_name="usuarios")

    def set_contrasena(self, contrasena_plana):
        self.contrasena = make_password(contrasena_plana)

    def verificar_contrasena(self, contrasena_plana):
        return check_password(contrasena_plana, self.contrasena)

    def save(self, *args, **kwargs):
        if self.contrasena:
            try:
                identify_hasher(self.contrasena)
            except ValueError:
                self.contrasena = make_password(self.contrasena)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.correo
