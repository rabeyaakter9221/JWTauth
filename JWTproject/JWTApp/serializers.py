from rest_framework import serializers 
from JWTApp.models import *
from django.contrib.auth import authenticate


class registerSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    confirm_Password = serializers.CharField(write_only=True)
    
    class Meta:
        model=UserModel
        fields=['username', 'email', 'password','confirm_Password','user_type']   
    
    def validate(self, data):
        if data['password'] != data['confirm_Password']:
            raise serializers.ValidationError("Password and Confirm Password do not match.")
        return data
    
    def create (self, validated_data):
        validated_data.pop('confirm_Password')
        user = UserModel.objects.create_user(**validated_data)
        return user
    
    
class LoginSerializer(serializers.Serializer):
    username = serializers.CharField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        user = authenticate(
            username=data['username'],
            password=data['password']
        )

        if not user:
            raise serializers.ValidationError("Invalid credentials")

        data['user'] = user
        return data
    
class stuffSerializer(serializers.ModelSerializer):
    class Meta:
        model= stuffModel
        fields='__all__'

