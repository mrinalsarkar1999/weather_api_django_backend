from rest_framework import serializers
from .models import WeatherRecord
from django.contrib.auth.models import User

class WeatherSeralizer(serializers.ModelSerializer):
    class Meta:
        model = WeatherRecord
        fields = '__all__'


class UserRegisterSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ['username', 'password', 'email', 'first_name', 'last_name']

    def create(self, validated_data):
        # User.objects.create_user automatically handles password hashing
        return User.objects.create_user(**validated_data)