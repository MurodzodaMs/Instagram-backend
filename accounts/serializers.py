from rest_framework import serializers
from profiles.models import Profile
from .models import CustomUser


class UserSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'email', 'password', 'phone', 'is_private']
        read_only_fields = ['id', 'is_private']
        

    def create(self, validated_data):
        user = CustomUser.objects.create_user(
            username=validated_data['username'],
            phone=validated_data['phone'],
            password=validated_data['password']
        )
        Profile.objects.create(user=user)
        return user



class UserProfileSerializer(serializers.ModelSerializer):
    username = serializers.CharField()

    class Meta:
        model = Profile
        fields = ['id', 'username', 'avatar']

# class ProfileSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = Profile
#         fields = ['id', 'username', 'email', 'phone', 'first_name', 'last_name']