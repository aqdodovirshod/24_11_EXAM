from rest_framework import serializers
from accounts.models import CustomUser

class RegisterSerializers(serializers.ModelSerializer):

    password = serializers.CharField(write_only=True)
    confirm_password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ("username", "email", "password", "confirm_password")
    
    def validate(self, attrs):
        password = attrs.get('password')
        confirm = attrs.get('confirm_password')
        if password != confirm:
            raise serializers.ValidationError({"passwords do not match"})
        return attrs
    
    def create(self, validated_data):
        validated_data.pop("confirm_password")
        user = CustomUser.objects.create_user(**validated_data)
        return user

class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

class RefreshSerializer(serializers.Serializer):
    token = serializers.CharField()

class LogoutSerializer(serializers.Serializer):
    token = serializers.CharField(write_only=True)
