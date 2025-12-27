from rest_framework import serializers
from django.contrib.auth.models import User
from django.contrib.auth import authenticate

class RegisterSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = [ 'email', 'username', 'password']
    
    def validate_username(self, value):
        if User.objects.filter(username = value).exists():
            raise serializers.ValidationError("Choose different username.")
        return value
    
    def validate_email(self, value):
        if value and User.objects.filter(username = value).exists():
            raise serializers.ValidationError("Email already used.")
        return value
    
    def create(self, validated_data):
        user = User.objects.create_user(
            username= validated_data["username"],
            email= validated_data["email"],
            password= validated_data["password"]
        )
        return user
    