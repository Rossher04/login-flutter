from rest_framework import serializers

from .models import Rol, Usuario


class RolSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rol
        fields = ["id", "nombre", "descripcion", "estado", "fecha_add"]
        read_only_fields = ["id", "fecha_add"]


class UsuarioSerializer(serializers.ModelSerializer):
    rol = RolSerializer(read_only=True)

    class Meta:
        model = Usuario
        fields = ["id", "nombre", "correo", "estado", "fecha_mod", "rol"]
        read_only_fields = ["id", "fecha_mod"]


class UsuarioCreateUpdateSerializer(serializers.ModelSerializer):
    rol_id = serializers.PrimaryKeyRelatedField(
        queryset=Rol.objects.all(),
        source="rol",
        write_only=True,
    )
    contrasena = serializers.CharField(write_only=True, trim_whitespace=False)

    class Meta:
        model = Usuario
        fields = ["id", "nombre", "correo", "contrasena", "estado", "rol_id"]
        read_only_fields = ["id"]

    def validate_correo(self, value):
        correo = value.strip().lower()
        if not correo.endswith(".edu"):
            raise serializers.ValidationError(
                "El correo debe ser institucional (.edu)"
            )
        return correo

    def validate_contrasena(self, value):
        if not value or len(value.strip()) < 8:
            raise serializers.ValidationError(
                "La contrasena no cumple los requisitos"
            )
        return value

    def create(self, validated_data):
        return Usuario.objects.create(**validated_data)

    def update(self, instance, validated_data):
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        instance.save()
        return instance


class LoginSerializer(serializers.Serializer):
    correo = serializers.EmailField()
    contrasena = serializers.CharField(write_only=True, trim_whitespace=False)

    def validate_correo(self, value):
        correo = value.strip().lower()
        if not correo.endswith(".edu"):
            raise serializers.ValidationError(
                "El correo debe ser institucional (.edu)"
            )
        return correo

    def validate_contrasena(self, value):
        if not value or len(value.strip()) < 8:
            raise serializers.ValidationError(
                "La contrasena no cumple los requisitos"
            )
        return value
